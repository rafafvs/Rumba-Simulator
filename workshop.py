
from components import Directions, generate_room, score_robot, render_whole_simulation
from random import choice, shuffle, randint, random

DIRS = [Directions.LEFT, Directions.RIGHT, Directions.UP, Directions.DOWN, Directions.STILL]

WIDTH = 10
HEIGHT = 10

ROOMS = 10

POPULATION_SIZE = 100

GENERATIONS = 100

def create_random_robot(moves):
	
	robot = []
	for move in range(moves):
		chosen_move = choice(DIRS)
		robot.append(chosen_move)
		
	return robot
	
	
def tournament_selection(population, fitnesses):
	#selection pressure
	size = 4
	winners = 2
	rounds = 2
	
	chosen = []
	robots_with_fitness = list(zip(fitnesses, population))
	for round in range(rounds):
		shuffle(robots_with_fitness)
		
		for idx in range(len(population)//size):
			tourn = robots_with_fitness[idx*size:(idx+1)*size]
			tourn = sorted(tourn, reverse = True)
			best_of = tourn[:winners]
			for best in best_of:
				chosen.append(best[::]) #hard copy da lista best [numero onde começa:numero onda acaba:saltos entre escolhas]
				
	return chosen
	

def crossover_reproduction(pop):
	offspring = []
	length = len(pop[0])
	for father, mother in zip(pop[0::2], pop[1::2]): #nao meter nada = meter 0 em [::] => [0::2] = [::2]
		cutoff = randint(0, length)
		offspring.append(father[:cutoff] + mother[cutoff:])
		offspring.append(mother[:cutoff] + father[cutoff:])

	
	return offspring
	

def mutate(population):
	for robot in population:
		for idx in range(len(robot)):
			if random() < 0.01:
				robot[idx] = choice(DIRS)
	return population
	
if __name__ == "__main__":
	
	population = []
	for i in range(POPULATION_SIZE):
		population.append(create_random_robot(WIDTH*HEIGHT))
		
	rooms = []
	for i in range(ROOMS):
		rooms.append(generate_room(WIDTH , HEIGHT))
		
		
	best_robots = []
	
	#main simulation cycle
	for gen in range(GENERATIONS):
		
		#apply fitness function
		fitnesses = []
		
		for robot in population:
			fitness = 0
			for room in rooms:
				fitness += score_robot(robot,room)
			fitnesses.append(fitness)
		
		#select the most fit robot
		chosen = tournament_selection(population, fitnesses)
		chosen = sorted(chosen, reverse = True)
		
		#list comprehension
		chosen_pop = [pair[1] for pair in chosen] #escolher o segundo na lista (começa em 0)
		best_robots.append(chosen_pop[0])
		
		print(chosen_pop[0].count(Directions.STILL))
		
		
		#reproduce
		offspring = crossover_reproduction(chosen_pop)
		
		#mutate
		population = mutate(offspring)
		
	render_whole_simulation(best_robots, rooms)