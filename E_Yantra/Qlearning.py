'''
*
*   ===================================================
*       CropDrop Bot (CB) Theme [eYRC 2025-26]
*   ===================================================
*
*  This script is intended to be an Boilerplate for 
*  Task 1B of CropDrop Bot (CB) Theme [eYRC 2025-26].
*
*  Filename:		Qlearning.py
*  Created:		    24/08/2025
*  Last Modified:	24/08/2025
*  Author:		    e-Yantra Team
*  Team ID:		    [ CB_2202 ]
*  This software is made available on an "AS IS WHERE IS BASIS".
*  Licensee/end user indemnifies and will keep e-Yantra indemnified from
*  any and all claim(s) that emanate from the use of the Software or
*  breach of the terms of this agreement.
*  
*  e-Yantra - An MHRD project under National Mission on Education using ICT (NMEICT)
*
*****************************************************************************************
'''
'''You can Modify the this file,add more functions According to your usage.
   You are not allowed to add any external packges,Beside the included Packages.You can use Built-in Python modules.
'''
import numpy as np
import random
import pickle
import os
import json

class QLearningController:
    def __init__(self, n_states=5, n_actions=5, filename="q_table.pkl"): 
        """
        Initialize the Q-learning controller.

        n_states (int): Usually 3 ('left', 'center', 'right') as various sensor readings
        n_actions (int): 3 actions: left, forward, right.
        """

        self.n_states = n_states
        self.n_actions = n_actions

        # === Configure your learning rate (alpha) and exploration rate (epsilon) here ===
        self.lr = 0.1 # Learning rate: how much new information overrides old
        self.epsilon = 0.2  # Exploration rate: chance of choosing a random action
        self.gamma = 0.9 #Discount factor for Q-Learning

        self.filename = filename

        # Initialize Q-table with zeros; dimensions: [states x actions]
        self.q_table = np.zeros((self.n_states, self.n_actions))

        # Action list: should be populated with your lineFollowers valid actions.The Below is just an Example.
        self.action_list = [0, 1, 2, 3, 4]  # Example: 0 = hard left, 1 = soft left, 2 = forward, 3 = soft right,  4 = hard right

        # Mapping of action index to specific commands (e.g., motor speeds)
        self.actions = {}

    def Get_state(self, sensor_data):
        """
        Convert raw sensor data into a discrete state index.
        
        Parameters:
        - sensor_data: Any sensor readings from your environment (e.g., distance sensors).
        
        Returns:
        - state (int): A unique index representing the current state.

        === TODO: Implement your logic to convert sensor_data to a discrete state ===
        """
        
        # Write Your Logic From here 
        '''
        left_corner = sensor_data.get('left_corner', 0)
        left = sensor_data.get('left', 0)
        middle = sensor_data.get('middle', 0)
        right = sensor_data.get('right', 0)
        right_corner = sensor_data.get('right_corner', 0)
        
        max_sensor = max(left_corner, left, middle, right, right_corner)

        if max_sensor == left_corner:
            return 0  # Far left
        elif max_sensor == left:
            return 1  # Left
        elif max_sensor == middle:
            return 2  # Center
        elif max_sensor == right:
            return 3  # Right
        elif max_sensor == right_corner:
            return 4  # Far right
        else:
            return 2  # fallback center
        '''

        # Deterministic mapping using np.argmax()
        sensors = [
            sensor_data.get('left_corner', 0),
            sensor_data.get('left', 0),
            sensor_data.get('middle', 0),
            sensor_data.get('right', 0),
            sensor_data.get('right_corner', 0)
        ]
        return int(np.argmax(sensors))
    
    
    def Calculate_reward(self, state, action = 0):
        """
        Calculate the reward based on the State.

        Parameters:
        - state: Current State of the Linefollower.

        Returns:
        - reward : The reward for the last action.

        === TODO: Implement your reward function here. 
                  For example, give +1 for going straight, -1 for hitting a wall, etc. ===
        """
        # Write Your Logic From here 
        # Reward centered forward highly, smooth steering moderately, penalize hard turns harshly if off center

        if state == 2 and action == 2:
            return 6  # perfect forward on center
        elif state == 2 and action in [1, 3]:
            return 2  # slight corrections on center
        elif state in [1,3] and action in [1, 2, 3]:
            return 4  # on edges with mild steer
        elif state in [0,4] and action in [0, 1, 3, 4]:
            return 2   # far edges with steer
        else:
            return -10  # bad or hard turn

        

       

    
    def update_q_table(self, state, action, reward, next_state):
        """
        Parameters:
        - state (int): Current state.
        - action (int): Action taken.
        - reward (float): Reward received.
        - next_state (int): State reached after taking the action.

        === TODO: Implement the Q-learning update rule here ===
        """
        # Write Your Logic From here #
        # Find index of action in action list
        a_idx = self.action_list.index(action)
        best_next = np.max(self.q_table[next_state])
        # Q-learning formula

        self.q_table[state][a_idx] = (
            (1 - self.lr) * self.q_table[state][a_idx] +
            self.lr * (reward + self.gamma * best_next)
        )  # Placeholder: replace with correct update

    def choose_action(self, state):
        """
        Choose an action to perform based on the current state.

        Uses an epsilon-greedy strategy:
        - With probability epsilon: choose a random action (exploration)
        - Otherwise: choose the best known action (exploitation)

        Parameters:
        - state (int): Current state index.

        Returns:
        - action : The action chosen (from action_list).

        === TODO: Replace with your epsilon-greedy selection logic ===
        """
        # Write Your Logic From here #
         
        '''
        if random.uniform(0, 1) < self.epsilon:
            # Explore: random action
            return random.choice(self.action_list)
        else:
            # Exploit: best known action
            action_idx = np.argmax(self.q_table[state])

        return self.action_list[action_idx]  # Currently returns fixed action (for testing)
        '''
        if state is None or not isinstance(state, int) or state < 0 or state >= self.n_states:
        # Default to random valid action if state is invalid
            return random.choice(self.action_list)
        if random.uniform(0, 1) < self.epsilon:
            return random.choice(self.action_list)
        else:
            action_idx = np.argmax(self.q_table[state])
            return self.action_list[action_idx]


    def perform_action(self, action):
        """
        Translate an action into motor commands or robot movement.

        Parameters:
        - action : Action selected by the agent.

        Returns:
        - left_speed : Speed for the left motor.
        - right_speed : Speed for the right motor.

        === TODO: Implement action-to-motor translation logic based on your robot ===
        """
        # Write Your Logic From here #
        '''
        left_motor_speed = 1
        right_motor_speed = 1
        return left_motor_speed, right_motor_speed
        '''
    

        # Use fractional speed commands for smooth arcs
        if action == 0:      # hard left
            return 0.01, 1
        elif action == 1:    # soft left
            return 0.2, 0.5
        elif action == 2:    # forward
            return 0.8, 0.8
        elif action == 3:    # soft right
            return 0.5, 0.2
        elif action == 4:    # hard right
            return 1, 0.01


    def save_q_table(self):
        """
        Save the current Q-table and parameters to a file.

        Useful for keeping learned behavior between runs.

        === INSTRUCTIONS: You may Save Additional Thing while saving but do not Remove the the following Parameters ===
        """
        with open(self.filename, 'wb') as f:
            pickle.dump({
                'q_table': self.q_table,
                'epsilon': self.epsilon,
                'n_action': self.n_actions,
                'n_states': self.n_states
                # Add any additional data you want to save
            }, f)

    def load_q_table(self):
        """
        Load the Q-table and parameters from file, if it exists.

        Returns:
        - True if data was loaded successfully, False otherwise.
        """
        if os.path.exists(self.filename):
            with open(self.filename, 'rb') as f:
                data = pickle.load(f)
            self.q_table = data.get('q_table', self.q_table)
            self.epsilon = data.get('epsilon', self.epsilon)
            self.n_actions = data.get('n_action', self.n_actions)
            self.n_states = data.get('n_states', self.n_states)
            # Load other data here if needed
            return True
        return False
       
    #def save_result_json(self):
        #result_data = {
            #"q_table": self.q_table.tolist()
       # }

      #  with open("result.json", "w") as f:
      #      json.dump(result_data, f)
       ## print("[INFO] result.json saved successfully")
    
    def save_result_json(self):
    # Round to 3 decimal places to reduce file size
        rounded_q_table = np.round(self.q_table, 3).tolist()
        result_data = {"q_table": rounded_q_table}
        with open("result.json", "w") as f:
            json.dump(result_data, f)
        print("[INFO] result.json saved successfully")
