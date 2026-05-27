Below are the original directions for the assignment:

The x+ algorithm begins with a two-dimensional square array of width and height 2n + 1. You are required to have n be at least 5. The four corner points of the array must first be set to initial values. The x and + steps are then performed alternately until all array values have been set.

The x-step: For each intersection of the 4 corners, set the midpoint of the 'x' to be the average of the four corner points plus a random value.
The +step: For each endpoint of a large '+', set the midpoint of each of the 3 neighboring tiles to be their average, plus a random value.

Each random value is multiplied by a scale constant, which decreases as depth increases. See how "magnitude" needs to affect the program in the description further below.

If you use Tkinter, you have more control over the size of the tiles of your map so you can achieve much higher resolution maps by having a larger value for n (note: Tkinter is not required, but it is an interesting challenge).


Requirements

The color shown on the screen is based on the altitude. That is, lower values correspond to things like water (blue) and beaches (yellow), while higher values correspond to grass (green) and snow (white).

You are required to have at least 4 partitions (with differing colors and symbols) based on altitude. i.e., water, sand, grass, snow.

Allow the user to specify a random seed (google "random seed Python"). This will cause the random number generation to always be the same based on the chosen seed.

Make it so that the random offset decreases by a magnitude of x (x is a variable the user inputs) as depth increases by 1. Let's suppose x = 2. Then, when depth is 1, you might have a random offset of random.randint(-16,16). When depth is 2, the random offset becomes random.randint(-8,8). This pattern continues regardless of the initial size and regardless of how much depth is allowed.

Utilize command-line arguments. The first argument is the name of the program, the second is the random seed, and the third is the change of random offset by order of magnitude as depth increases. So, when you run your program and want to specify a seed of 42 and a magnitude difference for offset of 2, you will run it as python3 land.py 42 2

Your code must be well documented.


Tips

Understand the algorithm, perfectly.
Design little by little!
Create a map that is continuously updated, rather than repeatedly making copies.
It is highly recommended that, until you your algorithm mostly working, you add a “sleep” delay at the end of every loop/recursive call to your function. This will help in visualizing what could be wrong with your algorithm.
