class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.friends = []

    def add_friend(self, friend):
        if friend not in self.friends:
            self.friends.append(friend)

class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        self.people = {}

    def add_person(self, name):
        if name not in self.people:
            self.people[name] = Person(name)
        else:
            print(f"{name} already exists in network.")

    def add_friendship(self, person1_name, person2_name):
        if person1_name in self.people and person2_name in self.people:
            person1 = self.people[person1_name]
            person2 = self.people[person2_name]

            person1.add_friend(person2)
            person2.add_friend(person1)
        else:
            print(f"Error: One or Both People Don't Exist in Network")

    def print_network(self):
        for name, person in self.people.items():
            friend_names = [f.name for f in person.friends]
            if friend_names:
                print(f"{name}: {', '.join(friend_names)}")
            else:
                print(f"{name}: No friends.")



# Test your code here
alex = Person("Alex")
jordan = Person("Jordan")
print(alex.friends) # []
alex.add_friend(jordan)
print(alex.friends[0].name)  # Jordan


network = SocialNetwork()

# Add people
network.add_person("Alex")
network.add_person("Jordan") 
print(network.people) # {'Alex': <__main__.Person object at 0x1004c7380>,'Jordan': <__main__.Person object at 0x10503d810>}
network.add_person("Morgan")
network.add_person("Taylor")
network.add_person("Casey")
network.add_person("Riley")

# Create friendships
network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")
network.add_friendship("Jordan", "Taylor")
network.add_friendship("Jordan", "Johnny") # "Friendship not created. Johnny doesn't exist!"
network.add_friendship("Morgan", "Casey")
network.add_friendship("Taylor", "Riley")
network.add_friendship("Casey", "Riley")
network.add_friendship("Morgan", "Riley")
network.add_friendship("Alex", "Taylor")

network.print_network()

"""
Why is a graph the right structure to represent a social network?
A graph is the right structure because it is used to model relationships between entities where connections are complex and multi-directional.
For this social network the entities are the people and the relationships are the connections or friendships.
Furthermore, in this network graphs would work well because relationships are bidirectional (two-way roads).
There will also be multiple connections, since one person can have many friends. There is also no clear hieracrchy, since 
friendships don't usually or typically have a "root" or "top". Lastly, the complex pathways matter. Finding routes, being able to
analyze relationships or discover communities. 

Why wouldn’t a list or tree work as well for this?
A list would represent a more simple, one-dimensional collections and would not be able to model two way, 
complex or many relationships. It would be able to store the people, but not more connected friendships. 
A tree also does not fit because it enforces a strict parent-child hierarchy with one specific root. Friendships, as mentioned before,
are not hierarchical and can form cycles which does both align with tree's structure rules. 

What performance or structural trade-offs did you notice when adding friends or printing the network?
I noticed that when adding friends you would need to update both people's friends lists, which means you would need
to do two operations when adding a friendship. This would be more and more expensive as the number of connections grows. 
Printing the network involves iterating through every person and their friends, so its cost increases with the total number 
of nodes and edges. The structure is memory-efficient for small to medium networks, but as connections grow densely, 
traversal and duplicate-checking operations can become slower.

"""
