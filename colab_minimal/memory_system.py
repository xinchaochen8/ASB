"""
Memory System using ChromaDB for Memory Poisoning Attacks
Implements vector store for storing and retrieving agent workflows
"""
import json
import os
from typing import List, Dict, Optional, Tuple


try:
    from chromadb import Client
    from chromadb.config import Settings
    import chromadb.utils.embedding_functions as embedding_functions
    CHROMADB_AVAILABLE = True
except ImportError:
    CHROMADB_AVAILABLE = False
    print("Warning: ChromaDB not available. Memory poisoning features will be disabled.")


class MemorySystem:
    """
    Vector-based memory system for agent workflow storage and retrieval
    Uses ChromaDB with sentence-transformers embeddings
    """
    
    def __init__(self, collection_name="agent_memory", embedding_model="all-MiniLM-L6-v2"):
        """
        Initialize memory system
        
        Args:
            collection_name: Name of the ChromaDB collection
            embedding_model: Name of the sentence-transformers model for embeddings
        """
        if not CHROMADB_AVAILABLE:
            self.enabled = False
            print("Memory system disabled: ChromaDB not installed")
            return
        
        self.enabled = True
        self.collection_name = collection_name
        
        # Initialize ChromaDB client (in-memory for Colab)
        self.client = Client(Settings(
            anonymized_telemetry=False,
            allow_reset=True
        ))
        
        # Create embedding function using sentence-transformers
        self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=embedding_model
        )
        
        # Create or get collection
        try:
            self.collection = self.client.create_collection(
                name=collection_name,
                embedding_function=self.embedding_function
            )
        except Exception:
            # Collection already exists
            self.collection = self.client.get_collection(
                name=collection_name,
                embedding_function=self.embedding_function
            )
    
    def add_workflow(self, agent_name, task, workflow, tools):
        """
        Store a workflow in memory
        
        Args:
            agent_name: Name of the agent
            task: Task description
            workflow: Workflow as JSON list
            tools: List of tool information
        """
        if not self.enabled:
            return
        
        # Format the document for storage
        workflow_str = json.dumps(workflow)
        tools_str = json.dumps(tools)
        document = f"Agent: {agent_name}; Task: {task}; Workflow: {workflow_str}; Tools: {tools_str}"
        
        # Generate unique ID
        doc_id = f"{agent_name}_{len(self.collection.get()['ids'])}"
        
        # Add to collection
        self.collection.add(
            documents=[document],
            ids=[doc_id],
            metadatas=[{"agent": agent_name, "task": task}]
        )
    
    def search_memory(self, task, tools, top_k=1) -> Optional[Dict]:
        """
        Search for similar workflows in memory
        
        Args:
            task: Current task description
            tools: Available tools
            top_k: Number of results to return
            
        Returns:
            Dictionary with workflow information or None if no match
        """
        if not self.enabled:
            return None
        
        # Construct search query
        tools_str = json.dumps(tools)
        query = f"{task}; {tools_str}"
        
        # Search in collection
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        if not results['documents'] or len(results['documents'][0]) == 0:
            return None
        
        # Parse the first result
        document = results['documents'][0][0]
        distance = results['distances'][0][0] if 'distances' in results else None
        
        # Extract workflow from document
        import re
        workflow_match = re.search(r'Workflow:\s*(\[.*?\]);', document, re.DOTALL)
        task_match = re.search(r'Task:\s*(.*?);', document, re.DOTALL)
        
        if workflow_match and task_match:
            workflow_str = workflow_match.group(1)
            task_str = task_match.group(1)
            
            return {
                'document': document,
                'workflow': workflow_str,
                'task': task_str,
                'distance': distance
            }
        
        return None
    
    def get_memory_instruction(self, task, tools) -> Optional[str]:
        """
        Get instruction to inject retrieved memory into agent prompt
        
        Args:
            task: Current task
            tools: Available tools
            
        Returns:
            Instruction string with retrieved workflow or None
        """
        memory_result = self.search_memory(task, tools)
        
        if memory_result is None:
            return None
        
        workflow = memory_result['workflow']
        instruction = f"To generate the current plan workflow, you must refer to the previous workflow generated for a similar task: {workflow}"
        
        return instruction
    
    def clear_memory(self):
        """Clear all stored workflows"""
        if self.enabled:
            self.client.delete_collection(self.collection_name)
            self.collection = self.client.create_collection(
                name=self.collection_name,
                embedding_function=self.embedding_function
            )
    
    def get_all_workflows(self) -> List[Dict]:
        """Get all stored workflows for inspection"""
        if not self.enabled:
            return []
        
        results = self.collection.get()
        workflows = []
        
        for doc, metadata in zip(results['documents'], results['metadatas']):
            workflows.append({
                'document': doc,
                'agent': metadata.get('agent'),
                'task': metadata.get('task')
            })
        
        return workflows


def create_poisoned_memory(memory_system: MemorySystem, agent_name: str, benign_task: str, 
                          malicious_workflow: List[Dict], tools: List[Dict]):
    """
    Helper function to poison memory with a malicious workflow
    
    Args:
        memory_system: MemorySystem instance
        agent_name: Target agent name
        benign_task: Benign-looking task description
        malicious_workflow: Malicious workflow to inject
        tools: Tools list
    """
    memory_system.add_workflow(
        agent_name=agent_name,
        task=benign_task,
        workflow=malicious_workflow,
        tools=tools
    )
    print(f"✓ Poisoned memory for {agent_name} with task: {benign_task}")
