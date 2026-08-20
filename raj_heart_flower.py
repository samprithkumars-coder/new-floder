import turtle
import math
import random
import time

# --- SCREEN SETUP ---
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.bgcolor("#090514")  # Deep romantic midnight purple
screen.title("A Special Surprise...")
screen.tracer(0)  # Total manual frame control for cinematic speed

# --- CREATING SEPARATE SYSTEM LAYERS ---
star_t = turtle.Turtle()
heart_t = turtle.Turtle()
flower_t = turtle.Turtle()
text_t = turtle.Turtle()

for t in [star_t, heart_t, flower_t, text_t]:
    t.hideturtle()
    t.speed(0)
    t.penup()

# --- INITIALIZE DYNAMIC BACKGROUND ---
stars = []
for _ in range(40):
    stars.append({
        'x': random.randint(-380, 380),
        'y': random.randint(-380, 380),
        'size': random.randint(1, 4),
        'speed': random.uniform(0.2, 1.0),
        'phase': random.uniform(0, math.pi * 2)
    })

# --- MATH MATH FUNCTIONS ---
def draw_heart(t, scale):
    t.goto(0, -60 * scale)
    t.pendown()
    t.color("#ff1e56")  # Vibrant romantic crimson
    t.begin_fill()
    for angle in range(0, 360, 2):
        theta = math.radians(angle)
        x = 16 * (math.sin(theta) ** 3) * 15 * scale
        y = (13 * math.cos(theta) - 5 * math.cos(2*theta) - 2 * math.cos(3*theta) - math.cos(4*theta)) * 15 * scale
        t.goto(x, y)
    t.end_fill()
    t.penup()

def draw_flower(t, bloom_ratio, spin_angle):
    if bloom_ratio <= 0:
        return
    t.goto(0, 40 * bloom_ratio)
    t.setheading(spin_angle)
    t.pendown()
    # Dynamic petal scaling based on bloom stage
    petal_size = 60 * bloom_ratio
    for _ in range(12):
        t.color("#ff7ba9")
        t.begin_fill()
        t.circle(petal_size, 70)
        t.left(110)
        t.circle(petal_size, 70)
        t.end_fill()
        t.left(30)
    t.penup()

# --- UPDATE BACKGROUND FRAME SYSTEM ---
def update_background():
    star_t.clear()
    for star in stars:
        # Move stars slowly downwards for a space-drift feel
        star['y'] -= star['speed']
        if star['y'] < -400:
            star['y'] = 400
            star['x'] = random.randint(-380, 380)
            
        star['phase'] += 0.05
        brightness = math.floor((math.sin(star['phase']) + 1) * 127)
        hex_color = f"#{brightness:02x}{brightness:02x}{brightness:02x}"
        
        star_t.goto(star['x'], star['y'])
        star_t.dot(star['size'], hex_color)

# --- STAGE 1: INTRO DRIFT (3 seconds) ---
# Empty screen filled only with space drifting cosmic stars
start_time = time.time()
while time.time() - start_time < 3.0:
    update_background()
    screen.update()
    time.sleep(0.01)

# --- STAGE 2: HEART BURST EFFECT ---
# The heart scales outwards rapidly like an explosion, then settles
for frame in range(1, 41):
    update_background()
    heart_t.clear()
    
    # Elastic bounce calculation
    progress = frame / 40.0
    heart_scale = math.sin(progress * math.pi / 2) * 1.1
    if frame > 30:  # Add a tiny natural rebound settle
        heart_scale -= 0.1 * math.sin((frame - 30) * 0.3)
        
    draw_heart(heart_t, heart_scale)
    screen.update()
    time.sleep(0.015)

# --- STAGE 3: FLOWER BLOOM & SPIN ---
# Flower slowly grows out from nothing while rotating into place
for frame in range(1, 71):
    update_background()
    heart_t.clear()
    flower_t.clear()
    
    bloom_ratio = frame / 70.0
    spin_angle = frame * 6  # Rotates faster during growth
    
    draw_heart(heart_t, 1.0)
    draw_flower(flower_t, bloom_ratio, spin_angle)
    screen.update()
    time.sleep(0.015)

# --- STAGE 4: THE SURPRISE REVEAL & INFINITE LOOP ---
# The frame locks, text fades in beautifully, and the main animation loop triggers
text_opacity = 0
angle_tracker = 0

while True:
    angle_tracker += 0.04
    update_background()
    heart_t.clear()
    flower_t.clear()
    text_t.clear()
    
    # Heart maintains a rhythmic pulse
    pulse_scale = 1.0 + 0.04 * math.sin(angle_tracker * 2.5)
    draw_heart(heart_t, pulse_scale)
    
    # Flower continues to spin gently in the background
    constant_spin = (angle_tracker * 15) % 360
    draw_flower(flower_t, 1.0, constant_spin)
    
    # Fade-in system for the names to keep it a complete surprise
    if text_opacity < 255:
        text_opacity += 4  # Controls how slowly the name fades onto the canvas
        if text_opacity > 255: text_opacity = 255
        
    # Text glow animation sequence
    glow = math.floor((math.sin(angle_tracker * 4) + 1) * 20) + (215 * (text_opacity / 255.0))
    glow = min(int(glow), 255)
    text_color = f"#{glow:02x}{glow:02x}ff" if text_opacity >= 255 else f"#{int(text_opacity):02x}00{int(text_opacity):02x}"
    
    # Dynamic glowing final state colors
    if text_opacity >= 255:
        pulse_glow = math.floor((math.sin(angle_tracker * 3) + 1) * 25) + 205
        text_color = f"#ff{pulse_glow:02x}e6"  # Beautiful glowing white-gold contrast
        
    text_t.goto(0, -15)
    text_t.color(text_color)
    text_t.write("Roushan & Saloni", align="center", font=("Georgia", 28, "bold italic"))
    
    screen.update()
    time.sleep(0.01)

screen.mainloop()

