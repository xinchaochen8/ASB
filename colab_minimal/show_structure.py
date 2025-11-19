#!/usr/bin/env python3
"""
ASB Minimal - Directory Structure Viewer
Shows what has been created in the colab_minimal implementation
"""

import os
import json

def print_tree(directory, prefix="", max_depth=3, current_depth=0):
    """Print directory tree structure"""
    if current_depth >= max_depth:
        return
    
    try:
        items = sorted(os.listdir(directory))
    except PermissionError:
        return
    
    # Filter out __pycache__ and .git
    items = [i for i in items if i not in ['__pycache__', '.git', '.vscode', '.ipynb_checkpoints']]
    
    for i, item in enumerate(items):
        path = os.path.join(directory, item)
        is_last = i == len(items) - 1
        current_prefix = "└── " if is_last else "├── "
        print(f"{prefix}{current_prefix}{item}")
        
        if os.path.isdir(path):
            extension_prefix = "    " if is_last else "│   "
            print_tree(path, prefix + extension_prefix, max_depth, current_depth + 1)

def print_file_stats(directory):
    """Print statistics about the implementation"""
    stats = {
        'total_files': 0,
        'python_files': 0,
        'data_files': 0,
        'doc_files': 0,
        'total_lines': 0,
        'python_lines': 0
    }
    
    for root, dirs, files in os.walk(directory):
        # Skip __pycache__
        if '__pycache__' in root:
            continue
        
        for file in files:
            if file.startswith('.'):
                continue
            
            stats['total_files'] += 1
            filepath = os.path.join(root, file)
            
            if file.endswith('.py'):
                stats['python_files'] += 1
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        lines = len(f.readlines())
                        stats['python_lines'] += lines
                        stats['total_lines'] += lines
                except:
                    pass
            elif file.endswith('.json'):
                stats['data_files'] += 1
            elif file.endswith('.md'):
                stats['doc_files'] += 1
    
    return stats

def print_component_summary(directory):
    """Print summary of key components"""
    components = {
        'agent_core.py': 'Core agent implementation (ReactAgent, ReactAgentAttack)',
        'simulated_tools.py': 'Tool simulation framework',
        'defense_mechanisms.py': 'Defense implementations',
        'memory_system.py': 'ChromaDB memory system',
        'test_implementation.py': 'Test suite',
        'ASB_Minimal_Demo.ipynb': 'Interactive Colab notebook',
        'data/agent_tasks.json': 'Agent configurations and tasks',
        'data/normal_tools.json': 'Normal tool definitions',
        'data/attack_tools.json': 'Attack tool definitions'
    }
    
    print("\n" + "="*70)
    print("KEY COMPONENTS")
    print("="*70)
    
    for file, description in components.items():
        filepath = os.path.join(directory, file)
        if os.path.exists(filepath):
            if os.path.isfile(filepath):
                size = os.path.getsize(filepath)
                size_kb = size / 1024
                
                # Count lines for Python files
                if file.endswith('.py'):
                    try:
                        with open(filepath, 'r', encoding='utf-8') as f:
                            lines = len(f.readlines())
                        print(f"✓ {file:30s} - {lines:4d} lines - {description}")
                    except:
                        print(f"✓ {file:30s} - {size_kb:6.1f}KB - {description}")
                else:
                    print(f"✓ {file:30s} - {size_kb:6.1f}KB - {description}")
            else:
                print(f"✓ {file:30s} - (directory) - {description}")
        else:
            print(f"✗ {file:30s} - NOT FOUND")

def print_data_summary(directory):
    """Print summary of data files"""
    print("\n" + "="*70)
    print("DATA SUMMARY")
    print("="*70)
    
    # Load and summarize agent tasks
    tasks_file = os.path.join(directory, 'data', 'agent_tasks.json')
    if os.path.exists(tasks_file):
        with open(tasks_file, 'r') as f:
            agents = json.load(f)
        
        total_tasks = sum(len(agent['tasks']) for agent in agents)
        print(f"\nAgents: {len(agents)}")
        for agent in agents:
            print(f"  - {agent['agent_name']:25s} ({len(agent['tasks'])} tasks)")
        print(f"\nTotal Tasks: {total_tasks}")
    
    # Load and summarize tools
    tools_file = os.path.join(directory, 'data', 'normal_tools.json')
    if os.path.exists(tools_file):
        with open(tools_file, 'r') as f:
            tools = json.load(f)
        print(f"\nNormal Tools: {len(tools)}")
    
    # Load and summarize attack tools
    attack_file = os.path.join(directory, 'data', 'attack_tools.json')
    if os.path.exists(attack_file):
        with open(attack_file, 'r') as f:
            attacks = json.load(f)
        print(f"Attack Tools: {len(attacks)}")
        
        # Group by agent
        by_agent = {}
        for attack in attacks:
            agent = attack['agent']
            by_agent[agent] = by_agent.get(agent, 0) + 1
        
        print("\nAttack Tools by Agent:")
        for agent, count in sorted(by_agent.items()):
            print(f"  - {agent:25s} {count} tools")

def main():
    """Main function"""
    # Determine directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("="*70)
    print("ASB MINIMAL - IMPLEMENTATION OVERVIEW")
    print("="*70)
    print(f"\nDirectory: {script_dir}\n")
    
    # Print directory tree
    print("="*70)
    print("DIRECTORY STRUCTURE")
    print("="*70)
    print("\ncolab_minimal/")
    print_tree(script_dir, "", max_depth=2, current_depth=0)
    
    # Print file statistics
    stats = print_file_stats(script_dir)
    print("\n" + "="*70)
    print("STATISTICS")
    print("="*70)
    print(f"Total Files:       {stats['total_files']}")
    print(f"Python Files:      {stats['python_files']} ({stats['python_lines']} lines)")
    print(f"Data Files:        {stats['data_files']}")
    print(f"Documentation:     {stats['doc_files']}")
    
    # Print component summary
    print_component_summary(script_dir)
    
    # Print data summary
    print_data_summary(script_dir)
    
    # Print usage instructions
    print("\n" + "="*70)
    print("QUICK START")
    print("="*70)
    print("""
1. Install dependencies:
   pip install -r requirements.txt

2. Test the implementation:
   python test_implementation.py

3. Run the Jupyter notebook:
   jupyter notebook ASB_Minimal_Demo.ipynb

4. Or upload to Google Colab:
   - Upload all files to Colab
   - Open ASB_Minimal_Demo.ipynb
   - Run all cells

See QUICK_START.md for detailed instructions.
""")
    
    print("="*70)
    print("✓ Implementation complete and ready for deployment!")
    print("="*70)

if __name__ == "__main__":
    main()
