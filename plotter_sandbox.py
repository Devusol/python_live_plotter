import matplotlib.pyplot as plt
import matplotlib.animation as animation

from collections import deque
import data_sim as ds


# Create a figure and axes
fig, ax = plt.subplots()

# Set up the initial plot

pts_per_plot = 100

# deque creates a FIFO list bounded to the specified 
# maximum length where appending a val to the end of 
# the list shifts existing objects down by 1 index

x = deque([None]*pts_per_plot,maxlen=pts_per_plot)
y = deque([None]*pts_per_plot,maxlen=pts_per_plot) 

line, = ax.plot(x, y)


# Function to generate data
def generate_data():

    idx=0
    while True:

        y_data = ds.sin(idx)

        x.append(idx)
        y.append(y_data)

        idx+=0.1
        yield x, y


# Function to update the plot
def animate(data):
    
    x, y = data
    line.set_data(x,y)

    ax.set_title('Sine Simulator')
    ax.relim()
    ax.autoscale_view()

    ax.set_ylim([-2,2])
    ax.grid(True)


# Create the animation
ani = animation.FuncAnimation(fig, animate, generate_data, interval=10)


# Show the plot
plt.show()