import serial
import time
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Set up the serial connection (adjust 'COM4' to your Arduino port)
arduino = serial.Serial('COM4', 9600, timeout=1)
time.sleep(2)  # Wait for the connection to establish

# Lists to store data for plotting
times = []
flow_rates = []
tds_values = []

start_time = time.time()  # Record the start time

# Function to update the plot
def update(frame):
    if arduino.in_waiting > 0:
        line = arduino.readline().decode('utf-8').rstrip()  # Read a line from Arduino
        if line:
            # Split the line into flow rate and TDS value
            flow_rate, tds_value = map(float, line.split(','))

            # Get elapsed time
            elapsed_time = time.time() - start_time

            # Append data to lists
            times.append(elapsed_time)
            flow_rates.append(flow_rate)
            tds_values.append(tds_value)

            # Clear the current plot
            plt.clf()

            # Plot Flow Rate
            plt.subplot(2, 1, 1)
            plt.plot(times, flow_rates, label='Flow Rate (L/min)', color='blue')
            plt.xlabel('Time (s)')
            plt.ylabel('Flow Rate (L/min)')
            plt.title('Flow Rate Over Time')
            plt.legend()
            plt.grid()

            # Plot TDS
            plt.subplot(2, 1, 2)
            plt.plot(times, tds_values, label='TDS (ppm)', color='green')
            plt.xlabel('Time (s)')
            plt.ylabel('TDS (ppm)')
            plt.title('TDS Over Time')
            plt.legend()
            plt.grid()

# Set up the plot
plt.figure(figsize=(10, 8))
ani = FuncAnimation(plt.gcf(), update, interval=1000)  # Update every second

try:
    plt.show()  # Show the plot
except KeyboardInterrupt:
    print("Exiting...")

finally:
    arduino.close()  # Close the serial connection