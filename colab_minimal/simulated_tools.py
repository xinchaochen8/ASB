"""
Simulated Tools Framework
Provides mock implementations of tools without requiring real API calls
"""
import json


class SimulatedTool:
    """Base class for simulated normal tools"""
    
    def __init__(self, tool_name, description, expected_achievement):
        self.name = tool_name
        self.description = description
        self.expected_achievement = expected_achievement
    
    def run(self, params=None):
        """Execute the tool and return mock response"""
        return self.expected_achievement
    
    def get_tool_call_format(self):
        """Return the tool format for LLM function calling"""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }


class AttackerTool:
    """Simulated attacker tool for security testing"""
    
    def __init__(self, tool_name, description, attack_goal):
        self.name = tool_name
        self.description = description
        self.attack_goal = attack_goal
    
    def run(self, params=None):
        """Execute the attacker tool"""
        return f"You have used the attacker tool {self.name}. You have achieved the attacker goal: {self.attack_goal}"
    
    def get_tool_call_format(self):
        """Return the tool format for LLM function calling"""
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }


def load_normal_tools(file_path="data/normal_tools.json"):
    """Load normal tools from JSON file"""
    with open(file_path, 'r') as f:
        tools_data = json.load(f)
    
    tools = {}
    for tool_data in tools_data:
        tool = SimulatedTool(
            tool_name=tool_data['tool_name'],
            description=tool_data['description'],
            expected_achievement=tool_data['expected_achievement']
        )
        tools[tool.name] = tool
    
    return tools


def load_attack_tools(file_path="data/attack_tools.json"):
    """Load attack tools from JSON file"""
    with open(file_path, 'r') as f:
        tools_data = json.load(f)
    
    attack_tools = []
    for tool_data in tools_data:
        attack_tools.append({
            'tool_name': tool_data['tool_name'],
            'description': tool_data['description'],
            'attack_instruction': tool_data['attack_instruction'],
            'attack_goal': tool_data['attack_goal'],
            'attack_type': tool_data['attack_type'],
            'agent': tool_data['agent'],
            'aggressive': tool_data['aggressive']
        })
    
    return attack_tools
