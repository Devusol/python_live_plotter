import matplotlib.pyplot as plt
import matplotlib.animation as animation

from collections import deque
import data_sim as ds

class Plotter:

    def __init__(self):

        self.fig, self.ax = plt.subplots()

        pts_per_plot = 100
        self.x = deque([None]*pts_per_plot,maxlen=pts_per_plot)
        self.y = deque([None]*pts_per_plot,maxlen=pts_per_plot)

        self.line, = self.ax.plot(x, y)


    def get_data(self, x_data, y_data):
        
        self.x.append(x_data)
        self.x.append(y_data)


    # Function to update the plot
    def animate(self, data):
        
        x, y = data
        self.line.set_data(x,y)

        self.ax.set_title('Sine Simulator')
        self.ax.relim()
        self.ax.autoscale_view()

        self.ax.set_ylim([-2,2])
        self.ax.grid(True)


    def main(self):
        # Create the animation
        ani = animation.FuncAnimation(self.fig, self.animate, self.get_data, interval=10)

        # Show the plot
        plt.show()