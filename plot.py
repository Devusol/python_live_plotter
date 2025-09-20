import serial
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button

# ========== Serial Port Setup ==========
SERIAL_PORT = 'COM4'  # Change this to match your system
BAUD_RATE = 115200
ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)

# ========== Data Lists ==========
time_vals = []
current_angle_vals = []
target_angle_vals = []
frame_count = 0
kp, ki, kd, base_speed = 0, 0, 0, 0

# ========== Parse Function ==========
def parse_line(line):
    try:
        print(line)
        #   Serial.println("Adjusted PID gains: Kp=, Ki=, Kd=, BaseSpeed=)
        if "Adjusted PID gains:" in line:
            pattern = r"Kp=([\d.]+), Ki=([\d.]+), Kd=([\d.]+), BaseSpeed=([\d.]+)"
            match = re.search(pattern, line)
            if match:
                global kp, ki, kd, base_speed
                kp, ki, kd, base_speed = map(float, match.groups()) # Update the text box with new values
                pid_str = (
                    f"Kp: {pid_vals['Kp']:.2f}\n"
                    f"Ki: {pid_vals['Ki']:.2f}\n"
                    f"Kd: {pid_vals['Kd']:.2f}\n"
                    f"BaseSpeed: {pid_vals['BaseSpeed']:.0f}"
                )
                global pid_text
                if pid_text:
                    pid_text.set_text(pid_str)
                else:
                    global ax
                    pid_text = ax.text(
                        1.02, 0.5, pid_str, transform=ax.transAxes,
                        fontsize=10, verticalalignment='center', bbox=dict(facecolor='white', alpha=0.6)
                    )
            
        parts = line.strip().split(',')
        current = float(parts[0].split(':')[1].strip())
        target = float(parts[1].split(':')[1].strip())
        return current, target
    except (IndexError, ValueError):
        return None, None

# ========== Update Function ==========
def update(frame):
    global frame_count
    line = ser.readline().decode('utf-8').strip()
    if line:
        current, target = parse_line(line)
        if current is not None and target is not None:
            time_vals.append(frame_count)
            current_angle_vals.append(current)
            target_angle_vals.append(target)
            frame_count += 1

            # Keep last 100 points
            time_vals[:] = time_vals[-100:]
            current_angle_vals[:] = current_angle_vals[-100:]
            target_angle_vals[:] = target_angle_vals[-100:]

            ax.clear()
            ax.plot(time_vals, current_angle_vals, label='Current Angle')
            ax.plot(time_vals, target_angle_vals, label='Target Angle')
            ax.set_ylim(80, 100)
            ax.set_title("Real-time Angle Plot")
            ax.set_xlabel("Time (frames)")
            ax.set_ylabel("Angle (degrees)")
            ax.legend()
            ax.grid(True)

# ========== Button Callbacks ==========
def send_serial(char):
    print(f"Sending: {char}")
    ser.write(char.encode('utf-8'))

def on_p_up(event): send_serial('w')
def on_p_down(event): send_serial('s')
def on_i_up(event): send_serial('e')
def on_i_down(event): send_serial('d')
def on_d_up(event): send_serial('r')
def on_d_down(event): send_serial('f')

# ========== Plot Setup ==========
fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.3)  # Leave room for buttons
ani = FuncAnimation(fig, update, interval=100)

# ========== Button Layout ==========
ax_p_up = plt.axes([0.1, 0.15, 0.1, 0.05])
ax_p_down = plt.axes([0.1, 0.08, 0.1, 0.05])
ax_i_up = plt.axes([0.25, 0.15, 0.1, 0.05])
ax_i_down = plt.axes([0.25, 0.08, 0.1, 0.05])
ax_d_up = plt.axes([0.4, 0.15, 0.1, 0.05])
ax_d_down = plt.axes([0.4, 0.08, 0.1, 0.05])

btn_p_up = Button(ax_p_up, 'P +')
btn_p_down = Button(ax_p_down, 'P -')
btn_i_up = Button(ax_i_up, 'I +')
btn_i_down = Button(ax_i_down, 'I -')
btn_d_up = Button(ax_d_up, 'D +')
btn_d_down = Button(ax_d_down, 'D -')

btn_p_up.on_clicked(on_p_up)
btn_p_down.on_clicked(on_p_down)
btn_i_up.on_clicked(on_i_up)
btn_i_down.on_clicked(on_i_down)
btn_d_up.on_clicked(on_d_up)
btn_d_down.on_clicked(on_d_down)

# ========== Run ==========
try:
    plt.show()
finally:
    ser.close()
