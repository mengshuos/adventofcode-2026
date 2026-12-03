# The order of travel is roygbv, and the order is fixed.
# We start at a r and start travelling to every subsequent waypoint.
# We need to keep track of the steps taken and what waypoint we are
# currently on.

# In part 2, we can now rearrange them to maximise the distance
# travelled.
input = "ygrvvrygryygggroogvyvygyryvvrygyvorooovggrovvyggyooggyvygrygyryoyygryryrygogrorygyrgygogvrggrogyyvgorggoggrryrrgrgyyrrogyrygryyvyyrygvoroyyrrygryyooyrygyyryoyvgyyrvgvrygggvyoggvgyogrvgyyvvgoygyggvrgvvrryyyggyryvyvovyggroyryyyogrryygygyrgyyvgvggggrvyorrrvyyygoryrgogyyyrryyoyoyvryoyooyrgyoorrggyggyyoggyoggogvyggrgoovyygyrygoygygyvvrgrrvrgrgrvgvyoyygrogovryygoygygvyggggrvyrgrgggyyryryyyyryvygrgrrorgoyyrorvgygggoryyoyrryrggyvoggrrgyyoyggoyyyyorrgoygoogyryrvryvggygrgrrggyyrrgorygrgyyyyvyvrryrogyvgrvvryggvgyogryyvoggvyyryrgorrorryrgrrgvygorrrvyrgyyoyyogyyoggvyvgrgoovrryrrrroyoygyygvvgrvyorrgvgyvyvgyrrrryrgyogyogyoyryvyoyvyryyggorryrrvygyvyyygroygrvggyrrgyvyyrrrgvrrggyyvggvgrorrryorvrgrgyvryoorygoygoyyrvvgryyyryyryggvvvrrvgogyryorogrgrrrrryoygyyyrrgrryyyvvgvrorgyvgyvyogryryyrvgyyrgyovygyvrgryggggyggyyrgggggoyyyygrrgryryyyvryorygyvvgrgrgvgogyygyvyryryyogggryyrrygygyygvgrryvorryoygyooryorrrgoyyyvoyyvgvryygrygvoygvyryyvyygggyvoorgogygyrorvvrrrryryggyyogrvvr"
waypoint_count = {}
for waypoint in input:
    if waypoint in waypoint_count:
        waypoint_count[waypoint] += 1
    else:
        waypoint_count[waypoint] = 1

current_waypoint = 0
total_distance = 0

hashmap = {"r": 0,
           "o": 1,
           "y": 2,
           "g": 3,
           "b": 4,
           "v": 5,}
print(waypoint_count)
for colour in ["r", "v", "b", "g", "y", "o"]:
    if colour in waypoint_count and waypoint_count[colour] > 0:
        if hashmap[colour] == current_waypoint:
            total_distance += waypoint_count[colour] * 6
        else:
            if current_waypoint > hashmap[colour]:
                total_distance += hashmap["v"] - current_waypoint + 1 + hashmap[colour]
            else:
                total_distance += hashmap[colour] - current_waypoint
            total_distance += (waypoint_count[colour] - 1) * 6 
            current_waypoint = hashmap[colour]
print(total_distance)