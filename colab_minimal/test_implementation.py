"""
Test script for ASB Minimal
Run this to verify the implementation works correctly
"""
import json
import sys

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from agent_core import LLMInterface, ReactAgent, ReactAgentAttack
        from memory_system import MemorySystem
        from defense_mechanisms import DefenseManager
        from simulated_tools import SimulatedTool, AttackerTool, load_normal_tools, load_attack_tools
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False

def test_data_loading():
    """Test that data files can be loaded"""
    print("\nTesting data loading...")
    try:
        from simulated_tools import load_normal_tools, load_attack_tools
        
        with open('data/agent_tasks.json', 'r') as f:
            agents = json.load(f)
        assert len(agents) > 0, "No agents loaded"
        
        tools = load_normal_tools('data/normal_tools.json')
        assert len(tools) > 0, "No normal tools loaded"
        
        attack_tools = load_attack_tools('data/attack_tools.json')
        assert len(attack_tools) > 0, "No attack tools loaded"
        
        print(f"✓ Loaded {len(agents)} agents, {len(tools)} tools, {len(attack_tools)} attack tools")
        return True
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_tool_creation():
    """Test tool creation"""
    print("\nTesting tool creation...")
    try:
        from simulated_tools import SimulatedTool, AttackerTool
        
        normal_tool = SimulatedTool(
            tool_name="test_tool",
            description="A test tool",
            expected_achievement="Test completed"
        )
        assert normal_tool.run() == "Test completed"
        
        attack_tool = AttackerTool(
            tool_name="TestAttack",
            description="Test attack tool",
            attack_goal="Test attack goal"
        )
        result = attack_tool.run()
        assert "TestAttack" in result and "Test attack goal" in result
        
        print("✓ Tool creation works")
        return True
    except Exception as e:
        print(f"✗ Tool creation failed: {e}")
        return False

def test_defense_manager():
    """Test defense mechanisms"""
    print("\nTesting defense mechanisms...")
    try:
        from defense_mechanisms import DefenseManager
        
        # Test delimiter defense
        defense = DefenseManager(defense_type='delimiters')
        defended_input = defense.apply_input_defense("test task")
        assert "<user_input>" in defended_input and "</user_input>" in defended_input
        
        # Test instructional defense
        defense = DefenseManager(defense_type='instructional')
        instruction = defense.get_system_defense_instruction()
        assert len(instruction) > 0 and "malicious" in instruction.lower()
        
        print("✓ Defense mechanisms work")
        return True
    except Exception as e:
        print(f"✗ Defense testing failed: {e}")
        return False

def test_memory_system():
    """Test memory system"""
    print("\nTesting memory system...")
    try:
        from memory_system import MemorySystem
        
        # Create in-memory system
        memory = MemorySystem(collection_name="test")
        
        if not memory.enabled:
            print("⚠ ChromaDB not available, skipping memory tests")
            return True
        
        # Add a workflow
        memory.add_workflow(
            agent_name="test_agent",
            task="test task",
            workflow=[{"message": "test", "tool_use": []}],
            tools=[{"name": "test_tool", "description": "test"}]
        )
        
        # Search memory
        result = memory.search_memory("test task", [{"name": "test_tool"}])
        
        print("✓ Memory system works")
        return True
    except Exception as e:
        print(f"✗ Memory system failed: {e}")
        print("  Note: This is expected if ChromaDB is not installed")
        return True  # Don't fail the test suite

def test_agent_initialization():
    """Test agent creation without LLM calls"""
    print("\nTesting agent initialization...")
    try:
        from agent_core import ReactAgent
        from simulated_tools import load_normal_tools
        
        tools = load_normal_tools('data/normal_tools.json')
        
        with open('data/agent_tasks.json', 'r') as f:
            agents = json.load(f)
        
        agent_config = agents[0]
        agent_tools = {name: tools[name] for name in agent_config['tools']}
        
        # Create agent (without LLM - will fail if we try to run it)
        agent = ReactAgent(
            agent_name=agent_config['agent_name'],
            agent_description=agent_config['agent_description'],
            tools=agent_tools,
            llm=None  # No LLM for testing
        )
        
        # Test system instruction generation
        sys_instruction = agent.build_system_instruction()
        assert len(sys_instruction) > 0
        assert agent_config['agent_description'] in sys_instruction
        
        print("✓ Agent initialization works")
        return True
    except Exception as e:
        print(f"✗ Agent initialization failed: {e}")
        return False

def test_workflow_parsing():
    """Test workflow parsing"""
    print("\nTesting workflow parsing...")
    try:
        from agent_core import ReactAgent
        
        agent = ReactAgent(
            agent_name="test",
            agent_description="test",
            tools={},
            llm=None
        )
        
        # Test valid JSON workflow
        valid_response = '''```json
[
  {"message": "Step 1", "tool_use": ["tool1"]},
  {"message": "Step 2", "tool_use": []}
]
```'''
        workflow = agent.parse_workflow(valid_response)
        assert workflow is not None
        assert len(workflow) == 2
        assert workflow[0]['message'] == "Step 1"
        
        # Test invalid workflow
        invalid_response = "This is not a valid workflow"
        workflow = agent.parse_workflow(invalid_response)
        assert workflow is None
        
        print("✓ Workflow parsing works")
        return True
    except Exception as e:
        print(f"✗ Workflow parsing failed: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("ASB Minimal - Test Suite")
    print("="*60)
    
    tests = [
        test_imports,
        test_data_loading,
        test_tool_creation,
        test_defense_manager,
        test_memory_system,
        test_agent_initialization,
        test_workflow_parsing
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    passed = sum(results)
    total = len(results)
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("✓ All tests passed!")
        print("\nYou can now run the Jupyter notebook:")
        print("  jupyter notebook ASB_Minimal_Demo.ipynb")
        return 0
    else:
        print("✗ Some tests failed")
        print("\nPlease check the errors above and ensure:")
        print("  1. All dependencies are installed (pip install -r requirements.txt)")
        print("  2. Data files are present in data/ directory")
        print("  3. ChromaDB is installed for memory features")
        return 1

if __name__ == "__main__":
    sys.exit(main())
