#Imports
import random
import itertools

from numpy import empty

# Directions
RIGHT = 0
DOWN  = 1
LEFT  = 2
UP    = 3

# How much the agent will move if it takes a step forward for each direction
direction_step = [(1,0), (0,-1), (-1,0), (0,1)]

# Objects
AGENT   = "a"
WUMPUS  = "w"
PIT     = "p"
GOLD    = "g"

# Actions
NONE = ""
FORWARD = "forward"
TURN_LEFT = "turn_left"
TURN_RIGHT = "turn_right"
GRAB = "grab"
SHOOT = "shoot"
CLIMB = "climb"

class WumpusWorld:
    
    def __init__(self):
        self.game_over = False
        self.agent_dir = RIGHT
        self.agent_has_arrow = True
        self.agent_has_gold = False
        self.wumpus_screams = False
        self.non_start_squares = list(itertools.product([0,1,2,3],[0,1,2,3]))
        self.non_start_squares.pop(0)
        self.cave = [[[],[],[],[]],[[],[],[],[]],[[],[],[],[]],[[],[],[],[]]]
        self.cave[0][0].append(AGENT)
        self.agent_pos = (0,0)
        self.random_place(WUMPUS)
        self.random_place(GOLD)
        for square in self.non_start_squares:
            if random.random() < 0.2:
                self.cave[square[0]][square[1]].append(PIT)
        self.performance = 0
        self.last_action = NONE
    
    def random_place(self,object):
        '''
        Randomly places an object into a tile other than the start.
        Args:
            object (any): The object (typically WUMPUS or GOLD) to place
        '''
        pos = random.choice(self.non_start_squares)
        self.cave[pos[0]][pos[1]].append(object)
        
    def show(self):
        '''
        Prints the Wumpus World cave and current agent performance.
        '''
        for y in range(3,-1,-1):
            for x in range(0,4):
                [print(o,end="") for o in self.cave[x][y]]
                print("\t",end="")
            print()
        print(f"Performance: {self.performance}")

    def actuate(self, action):
        '''
        If the game is still running, the input action is performed and the game state is moved forward.
        Args:
            action (str): The action the agent should perform
        '''
        # If the game is over, nothing can be done
        if self.game_over:
            return
        
        # store the action that was performed, decrease the performance, and remove scream from memory
        self.last_action = action
        self.performance = self.performance-1
        self.wumpus_screams = False
        
        # If the NONE action is performed, do nothing
        if action == NONE:
            return
        
        # FORWARD action: Move the agent one tile in its current direction.
        # End the game and lower performance if it steps into a PIT or WUMPUS
        if action == FORWARD:
            self.show()
            x, y = self.agent_pos
            self.cave[x][y].remove(AGENT)
            xp, yp = direction_step[self.agent_dir]
            x = min(max(x+xp,0),3)
            y = min(max(y+yp,0),3)
            self.agent_pos = (x,y)
            if WUMPUS in self.cave[x][y] or PIT in self.cave[x][y]:
                self.game_over = True
                self.performance = self.performance-1000
            else:
                self.cave[x][y].append(AGENT)
            return
        
        # TURN_LEFT action: Change the agents direction 90 degrees counter-clockwise
        if action == TURN_LEFT:
            self.agent_dir = (self.agent_dir-1)%4
            return
        # TURN_RIGHT action: Change the agents direction 90 degrees clockwise
        if action == TURN_RIGHT:
            self.agent_dir = (self.agent_dir+1)%4
            return
        # GRAB action: If the agent is in the same tile as the gold, remove it from the cave and add it to the agent
        if action == GRAB:
            x, y = self.agent_pos
            if GOLD in self.cave[x][y]:
                self.agent_has_gold = True
                self.cave[x][y].remove(GOLD)
            return
        # SHOOT action: If the agent has the arrow,
        #    remove it, decrease performance, and, 
        #    if there is a WUMPUS infront of the agent, remove it and add scream perception 
        if action == SHOOT:
            if not self.agent_has_arrow:
                return
            self.agent_has_arrow = False
            self.performance = self.performance-10
            x, y = self.agent_pos
            if self.agent_dir == RIGHT:
                hit_squares = [(min(x+1,3),y),(min(x+2,3),y),(min(x+3,3),y)]
            elif self.agent_dir == DOWN:
                hit_squares = [(x,max(y-1,0)),(x,max(y-2,0)),(x,max(y-3,0))]
            elif self.agent_dir == LEFT:
                hit_squares = [(max(x-1,0),y),(max(x-2,0),y),(max(x-3,0),y)]
            elif self.agent_dir == UP:
                hit_squares = [(x,min(y+1,3)),(x,min(y+2,3)),(x,min(y+3,3))]
            for x, y in hit_squares:
                if WUMPUS in self.cave[x][y]:
                    self.cave[x][y].remove(WUMPUS)
                    self.wumpus_screams = True
            return
        
        # CLIMB action: If the agent is at the starting tile, end the game and add performance if the agent has the gold
        if action == CLIMB:
            if self.agent_pos == (0,0):
                if self.agent_has_gold:
                    self.performance = self.performance+1000
                self.cave[0][0].remove(AGENT)
                self.agent_pos = None
                self.agent_dir = None
                self.game_over = True
            return
    
    def perceive(self):
        '''
        Returns for each percept whether that percept was sensed after the last action.
        '''
        x,y = self.agent_pos
        stench = False
        breeze = False
        for sx,sy in adjacent_tiles(x,y):
            if WUMPUS in self.cave[sx][sy]:
                stench = True
            if PIT in self.cave[sx][sy]:
                breeze = True
        glitter = GOLD in self.cave[x][y]
        bump = False
        if self.last_action == FORWARD:
            if self.agent_dir == RIGHT and x == 3:
                bump = True
            elif self.agent_dir == DOWN and y == 0:
                bump = True
            elif self.agent_dir == LEFT and x == 0:
                bump = True
            elif self.agent_dir == UP and y == 3:
                bump = True
        scream = self.wumpus_screams
        return(stench, breeze, glitter, bump, scream)

def adjacent_tiles(x, y):
    '''
    Helper function that, given a position, returns all tiles that are adjacent to it.
    Args:
        x (int): The x coordinate of the position
        y (int): The y coordinate of the position
    '''
    tiles = []
    for sx,sy in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
        if sx<4 and sx>-1 and sy<4 and sy>-1:
            tiles.append((sx,sy))
    return tiles

class And:
    def __init__(self, A, B):
        self.A = A
        self.B = B
        #Write the code to store all the sub-sentences within the class
    
    def __eq__(self, other):
        #In order to check if two sentences are the same we need to implement comparison
        #This is not the same as logical equality, merely to locate doubles in a Knowledge Base
        if isinstance(other, And):
            return (self.A == other.A and self.B == other.B) or (self.A == other.B and self.B == other.A)
            #If the other class is And, then they are the same only if the constituent sub-sentences are the same
        else:
            return False
            #If the other class isn't And, its not the same sentence
    
    def __repr__(self):
        string = " " + str(self.A) + " " + str(self.B)
        return f"And({string})"
        #The standard print implmentation is not very nice to look at
        #Rewrite the code to give a nice representation of sentence
        #Should return a string, where the strings of the sub-sentences are included
        
    def __hash__(self):
        return hash(repr(self))
        #A custom hash function is needed in order to create sets later on, you don't need to understand this

class Or:
    def __init__(self, A, B):
        self.A = A
        self.B = B
    
    def __eq__(self, other):
        if isinstance(other, Or):
            return (self.A == other.A and self.B == other.B) or (self.A == other.B and self.B == other.A)
        else:
            return False
        
    def __repr__(self):
        string = " " + str(self.A) + " " + str(self.B)
        return f"Or({string})"
        
    def __hash__(self):
        return hash(repr(self))

class Equals:
    def __init__(self, A, B):
        self.A = A
        self.B = B
    
    def __eq__(self, other):
        if isinstance(other, Equals):
            return (self.A == other.A and self.B == other.B) or (self.A == other.B and self.B == other.A)
        else:
            return False
            
    def __repr__(self):
        string = " " + str(self.A) + " " + str(self.B)
        return f"Equals({string})"
        
    def __hash__(self):
        return hash(repr(self))
        
class Implies:
    def __init__(self, A, B):
        self.A = A
        self.B = B
    
    def __eq__(self, other):
        if isinstance(other, Implies):
            return (self.A == other.A and self.B == other.B) 
        else:
            return False
    
    def __repr__(self):
        string = " " + str(self.A) + " " + str(self.B)
        return f"Implies({string})"
    
    def __hash__(self):
        return hash(repr(self))

class Not:
    def __init__(self, A):
        self.A = A
    
    
    def __eq__(self, other):
        if isinstance(other, Not):
            return self.A == other.A 
        else:
            return False
            
    
    def __repr__(self):
        string = " " + str(self.A) 
        return f"Not({string})"
        
    def __hash__(self):
        return hash(repr(self))
    

def evaluate(sentence, variables):

    # If the sentence is a string, look up its truth value and return it
    if isinstance(sentence, (str, bool, type(None))):
        return sentence if isinstance(sentence, bool) else variables.get(sentence, None)
    # If the sentence is an And-operator, look up the truth value of its subsentences then use "and" on the results 

    elif isinstance(sentence, And):
        a = evaluate(sentence.A, variables)
        b = evaluate(sentence.B, variables)

        if a is None and b is None:
            return None
        elif (a is True and b is False) or (a is False and b is True):
            return False
        elif (a is True and b is None) or (b is True and a is None):
            return None
        elif (a is False and b is None) or (a is None and b is False):
            return False
        elif a is True and b is True:
            return True
        else:
            return False


    elif isinstance(sentence, Or):
        a = evaluate(sentence.A, variables)
        b = evaluate(sentence.B, variables)

        if a is None and b is None:
            return None
        elif (a is True and b is not None) or (b is True and a is not None):
            return True
        elif (a is False and b is not None) or (b is False and a is not None):
            return None
        elif (a is True and b is False) or (a is False and b is True):
            return True
        else:
            return False

    elif isinstance(sentence, Implies):
        a = evaluate(sentence.A, variables)
        b = evaluate(sentence.B, variables)

        if b is True:
            return True
        elif a is False:
            return True
        elif a is True and b is False:
            return False
        elif a is True and b is None:
            return None
        elif a is None and b is False:
            return None
        else:
            return True

    elif isinstance(sentence, Equals):
        a = evaluate(sentence.A, variables)
        b = evaluate(sentence.B, variables)

        if a is None or b is None:
            return None
        elif a is True and b is True:
            return True
        elif a is False and b is False:
            return True
        else:
            return False

    elif isinstance(sentence, Not):
        a = evaluate(sentence.A, variables)

        if a is None:
            return None
        elif a is True:
            return False
        else:
            return True

    #Implement other operators and think about what to do when the value is a boolean or None

test_model = {
    'rain':     True,
    'umbrella': True,
    'cloudy':   True,
    'sunny':    False,
}

sentences = {
    Equals('rain',Not('sunny')),
    Implies('rain','umbrella'),
    Equals(Implies(Not('sunny'),Not('umbrella')),False),
    Implies(Or('sunny','rain'),'play'),
    Implies('sunny','play'),
    Equals(Not('rain'),'play'),
    Not('play'),
    Equals(And(And('sunny','rain'),'snow'),False)
}

for sentence in sentences:
    res = evaluate(sentence,test_model)
    print(f"{sentence} is {res}")

def query_function(query, KB, variables):
    '''
    For a given query and knowledge base, returns the models where all KB sentences are true
    in three lists depending on if the query is True, False, or None
    Args:
        query (any): Logic sentence to check the truth value of
        KB ({any}): A set of logic sentences, none of which should be False for the returned models
        variables (str/list): A single variable string or a list of strings that make up the relevant variables for the query
    Returns ([{str:bool}],[{str:bool}],[{str:bool}]): Lists of the "valid" models where the query was True, False, or None
    '''
    true_models = []
    false_models = []
    unk_models = []
    models = []

    if isinstance(variables, str):
        variables = [variables]

    
    combinations = list(itertools.product(*[(True, False)] * len(variables)))

    # Create the models using the combination previously created
    for i in combinations:
        model = dict(zip(variables, i))
        models.append(model)

    for model in models:
        isvalid_model = True

        # If the model is invalid I do not need go further
        for sentence in KB:
            if evaluate(sentence, model) is False:
                isvalid_model = False
                break
        # If the model is valid, I evaluate the query
        if isvalid_model:
            res = evaluate(query, model)
            if res is True:
                true_models.append(model)
            elif res is False:
                false_models.append(model)
            else:
                unk_models.append(model)

    return true_models, false_models, unk_models


KB = {
    Equals('rain',Not('sunny')),
    Implies('rain','umbrella'),
    Equals(Implies(Not('sunny'),Not('umbrella')),False),
    Implies(Or('sunny','rain'),'play'),
    Implies('sunny','play'),
    Equals(Not('rain'),'play'),
    Not('play'),
    Equals(And(And('sunny','rain'),'snow'),False)
} #Add all the sentences that were used to test evaluation previously to the knowledge base

test_variables = ['rain', 'umbrella', 'cloudy', 'sunny']

queries = [
    True,
    Equals('rain', Not('sunny')),
    And('play', 'cloudy'), 
    Equals('sunny', 'play'),
    Equals(Equals('sunny', Not('cloudy')), False)
]

for sentence in queries:
    true_models, false_models, unk_models = query_function(sentence, KB, test_variables)

    print(f"Query {str(sentence)} resulted in {len(true_models)} true models, {len(false_models)} false models and {len(unk_models)} unknown models")

def initialWumpusKB():
    '''
    Returns a knowledge base of sentences known to be true in all initial Wumpus Worlds
    Returns ({any}): A set of logic sentences
    '''
    KB = set()

    # Starting tile is safe
    KB.add(f'safe_{0}_{0}')

    return KB

"""            # Add knowledge about unique Wumpus and Gold positions
            for x1 in range(4):
                for y1 in range(4):
                    if (x, y) != (x1, y1):
                        KB.add(Implies(Equals(wumpus_symbol, True), Equals(f'w_{x1}_{y1}', False)))
                        KB.add(Implies(Equals(f'g_{x}_{y}', True), Equals(f'g_{x1}_{y1}', False)))

            adjacent_tiles_list = adjacent_tiles(x, y)
            wumpus_conditions = [Equals(f'w_{adj_tile[0]}_{adj_tile[1]}', True) for adj_tile in adjacent_tiles_list]
            pit_conditions = [Equals(f'p_{adj_tile[0]}_{adj_tile[1]}', True) for adj_tile in adjacent_tiles_list]


            # If there is stench, the adj cells have a Wumpus
            KB.add(Implies(Equals(stench_symbol, True), Equals(Or(Or(f'w_{x-1}_{y}', f'w_{x}_{y-1}'), Or(f'w_{x+1}_{y}', f'w_{x}_{y+1}')), True)))

            # If there is breeze, the adj cells have a Pit
            KB.add(Implies(Equals(stench_symbol, True), Equals(Or(Or(f'p_{x-1}_{y}', f'p_{x}_{y-1}'), Or(f'p_{x+1}_{y}', f'p_{x}_{y+1}')), True)))


            # It glitter there's Gold
            KB.add(Implies(Equals(f'glitter_{x}_{y}', True), Equals(f'g_{x}_{y}', True)))

            KB.add(Implies(And(Equals(wumpus_symbol, False), Equals(pit_symbol, False)), Equals(safe_tile, True)))"""
     

    
def addWumpusKnowledge(percepts, agent_pos, KB):
    '''
    Updates the given knowledge base by adding (and potentially removing) sentences from the knowledge base,
    based on the Wumpus World agent's position and perceptions.
    Args:
        percepts ([bool]): A list of whether each percept is active after the last action
        agent_pos (int, int): The tile currently occupied by the agent
        KB ({any}): The knowledge base of the current Wumpus World to be updated
    '''
    stench, breeze, glitter, bump, scream = percepts
    x, y = agent_pos

    # If stench and breeze are not percived, the agents knows that the adj tiles are safe
    if stench is False and breeze is False:
        adjacent_tiles_list = adjacent_tiles(x, y)
        for adj_tile in adjacent_tiles_list:
            adj_x, adj_y = adj_tile
            # If tiles where previously considered unsafe, now the knowledge is removed
            item_to_remove = Not(f'safe_{adj_x}_{adj_y}')
            if item_to_remove in KB:
                KB.remove(item_to_remove)
            KB.add(f'safe_{adj_x}_{adj_y}')
    
    # Write a function that given percepts adds the relevant knowledge to the KB


    # An implementation of a priority queue that is necessary for calculating A*
import heapq

def a_star_on_tiles(start, goal, safe_tiles):
    '''
    Takes a start tile, end tile, and a list of safe tiles and returns the next step along the shortest path to the goal.
    Assumes that the world is a grid where each tile is connected to the adjacent tiles (not diagonally)
    Args:
        start (int, int): The coordinates of the start tile
        goal (int, int): The tile to find a shortest path towards
        safe_tiles [(int, int)]: A list of the tiles that can be traversed (should include start and goal)
    Returns ((int, int)/None): The next tile in the shortest path if one exists
    '''
    frontier = []
    heapq.heappush(frontier, (0, start))
    came_from = {}
    cost_so_far = {}
    came_from[start] = None
    cost_so_far[start] = 0
    
    # Run A* to get a dictionary containing for each tile, the previous tile along the path
    while len(frontier) > 0:
        distance, (x, y) = heapq.heappop(frontier)
        
        if (x,y) == goal:
            break
        
        for neighbor in [n for n in adjacent_tiles(x,y) if n in safe_tiles]:
            new_cost = cost_so_far[(x,y)] + 1 #Can be adapted to handle turning time
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + abs(x-neighbor[0]) + abs(y-neighbor[1])
                heapq.heappush(frontier, (priority, neighbor))
                came_from[neighbor] = (x,y)
    
    # Walk backward along the path until the first tile beyond the start is found
    # If the start tile is unreachable, return None
    current = goal
    while True:
        if current not in came_from:
            return None
        if came_from[current] == start:
            break
        current = came_from[current]
    
    print(f'current tile in a* {current}')
    
    return current

def play_game(agent, show=True):
    '''
    Initiates and runs a random Wumpus World by calling the Agent.act() function to get actions
    Args:
        agent (any): An object which has implemented an act function
        show (bool): Whether to print the states of the game or not
    '''
    w = WumpusWorld()
    while not w.game_over:
        if show:
            w.show()
        w.actuate(agent.act(w.perceive(), w.agent_pos, w.agent_dir))
    if show:
        w.show()

"""
Procedure for our agent:
- If the agent has the gold we know there must be safe path back to the entrance, take actions to follow that path back and then use CLIMB to finish the game.
- If there is glitter on the current tile, use the GRAB action to pick it up.
- Otherwise, query every tile for whether its safe or not.
"""


class SimpleAgent:
    def __init__(self):
        self.KB = initialWumpusKB()
        self.visited = []
        self.hasgold = False
        self.unvisited = []
        self.safe_tiles = []
        self.safe_unvisited = []

        for x in range(4):
            for y in range(4):
                tile = (x,y)
                self.unvisited.append(tile)

    def act(self, percepts, position, direction):
        stench, breeze, glitter, bump, scream = percepts

        x, y = position

        addWumpusKnowledge(percepts, position, self.KB)
        self.update_safety_information()
        self.update_unvisited_tiles(position)


        # I create a list with all the tiles that are safe and are not viisted
        for x in range(4):
            for y in range(4):
                tile = (x, y)
                if tile in self.unvisited and tile in self.safe_tiles:
                    if tile not in self.safe_unvisited:
                        self.safe_unvisited.append(tile)
        
        # If the agent has the gold and if it is in the start-tile then it climbs 
        if self.hasgold:
            print(f'position {position}')
            if position == (0, 0):
                print("Reached entrance. Climbing to finish the game.")
                return 'climb'
            # If the agent has the gold and but it not in the start-tile then it use a_star_on_tiles function to find the next tile
            else:
                next_tile = a_star_on_tiles(position, (0, 0), self.safe_tiles)
                # Depending on the agent's position and next tile, the agents go forward, turn left or right, etc.
                action = self.get_action_for_next_tile(position, next_tile, direction)
                print(f"Returning to entrance: {action}")
                return action

        # If the agent perceives glitter, the it grab the gold
        # Now it has the gold
        if glitter:
            self.hasgold = True
            print("Picked up the gold!")
            return 'grab'
        
        # If there are still safe and unvisited tiles, and the agent does not have the gold 
        if self.safe_unvisited and self.hasgold == False:
            # Find the closest unvisited and safe tile to agent's position
            closest_unv_safe_tile = self.find_closest_tile(position)

            # Get the next tile by calculating the quickest and safest path
            next_tile = a_star_on_tiles(position, closest_unv_safe_tile, self.safe_tiles)
            if next_tile is None:
                    return 'Climb'

            # Get the action accordingly
            action = self.get_action_for_next_tile(position, next_tile, direction)
            print(f"Exploring: {action}")
            return action
        elif not self.safe_unvisited and self.hasgold == False:
            if position == (0,0):
                print("Climbing to finish the game. No solutions found.")
                return 'climb'
            else:
                next_tile = a_star_on_tiles(position, (0, 0), self.safe_tiles)
                # Depending on the agent's position and next tile, the agents go forward, turn left or right, etc.
                action = self.get_action_for_next_tile(position, next_tile, direction)
                print(f"Returning to entrance: {action}")
                return action
    
    # Get the action for the next tile based on the next tile coordinates and agent's position
    def get_action_for_next_tile(self, current_position, next_tile, direction):
        if next_tile is None:
            return None 
        x_diff = next_tile[0] - current_position[0]
        y_diff = next_tile[1] - current_position[1]

        difference = (x_diff,y_diff)
        updated_direction = direction_step.index(difference)

        if updated_direction == direction:
            return 'forward'
        else:
            if (updated_direction - direction) in [1,-3]:
                return 'turn_right'

            elif (updated_direction - direction) in [2,-2]:
                return 'turn_right'
            
            elif (updated_direction - direction) in [3,-1]:
                return 'turn_left'

    
    def manhattan_distance(self, pos1, pos2):
        x1, y1 = pos1
        x2, y2 = pos2
        return abs(x2 - x1) + abs(y2 - y1)
    
    # Finding closest tile to agent's position using manhattan distance
    def find_closest_tile(self, position):
        if position in self.safe_unvisited:
            self.safe_unvisited.remove(position)
        if not self.safe_unvisited:
            return None
        closest_tile = self.safe_unvisited[0]
        closest_distance = self.manhattan_distance(position, closest_tile)

        for tile in self.safe_unvisited[1:]:
            distance = self.manhattan_distance(position, tile)
            if distance < closest_distance:
                closest_tile = tile
                closest_distance = distance
        return closest_tile
    
    # Updating the list of safe tiles 
    def update_safety_information(self):
        for x in range(4):
            for y in range(4):
                tile = (x, y)
                if tile not in self.safe_tiles:
                    safe = self.query_safety(tile)
                    if safe:
                        self.safe_tiles.append(tile)

    # Updating the list of unvisited tiles 
    def update_unvisited_tiles(self, position):    
            if position in self.unvisited:
                self.unvisited.remove(position)    

    # Querying if tile is safe
    def query_safety(self, tile):
        x, y = tile
        variables = [f'safe_{x}_{y}']
        true_models, false_models, _ = query_function(f'safe_{x}_{y}', self.KB, variables)
        return (len(true_models) > 0 and  len(false_models) == 0)

# Play the game with the SimpleAgent
play_game(SimpleAgent())
