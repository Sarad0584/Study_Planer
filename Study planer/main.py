import sys
import os

# Get the path to the study-planner-agent directory
agent_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "study-planner-agent")

# Add the agent directory to sys.path so imports work
sys.path.insert(0, agent_dir)

# Change the current working directory to the agent directory
# This ensures that all the relative paths like "inputs/topics.json" work properly
os.chdir(agent_dir)

# Import the main module from the agent and run it
import main

if __name__ == "__main__":
    main.main()
