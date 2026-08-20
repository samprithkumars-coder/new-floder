import turtle
import math
import random
import time

# --- CINEMATIC WINDOW SETUP ---
screen = turtle.Screen()
# 21:9 Cinematic Widescreen Aspect Ratio (1000x500)
screen.setup(width=1000, height=500)
screen.bgcolor("#04020a")  # Deep cosmic void black
screen.title("A Cinematic Presentation...")
screen.tracer(0)  # Total manual frame control for cinematic speed

# --- LAYER MANAGERS ---
bg_t = turtle.Turtle()      # Deep nebula stars
mid_t = turtle.Turtle()     # Shooting stars / meteors
heart_t = turtle.Turtle()   # Dynamic heart layer
flower_t = turtle.Turtle()  # Rotating floral elements
text_t = turtle.Turtle()    # Text reveal layer
sparkle_t = turtle.Turtle() # Magic particle trails

for t in [bg_t, mid_t, heart_t, flower_t, text_t, sparkle_t]:
    t.hideturtle()
    t.speed(0)
    t.penup()

# --- COSMIC ENVIRONMENT ENVIRONMENT ---
stars = []
for _ in range(60):
    stars.append({
        'x': random.randint(-500, 500),
        'y': random.randint(-250, 250),
        'size': random.uniform(0.5, 2.5),
        'speed': random.uniform(0.1, 0.4), # Parallax depth layers
        'phase': random.uniform(0, math.pi * 2)
    })

shooting_stars = []

# --- MATHEMATICAL CINEMA ENGINES ---
def draw_heart(t, scale, y_offset=-40):
    t.goto(0, (-60 * scale) + y_offset)
    t.pendown()
    t.color("#e60042")  # Deep cinematic crimson blood rose
    t.begin_fill()
    for angle in range(0, 360, 2):
        theta = math.radians(angle)
        x = 16 * (math.sin(theta) ** 3) * 14 * scale
        y = (13 * math.cos(theta) - 5 * math.cos(2*theta) - 2 * math.cos(3*theta) - math.cos(4*theta)) * 14 * scale + y_offset
        t.goto(x, y)
    t.end_fill()
    t.penup()

def draw_flower(t, bloom_ratio, spin_angle, y_offset=-40):
    if bloom_ratio <= 0: return
    t.goto(0, (40 * bloom_ratio) + y_offset)
    t.setheading(spin_angle)
    t.pendown()
    petal_size = 55 * bloom_ratio
    for _ in range(12):
        t.color("#ff6699")  # Vibrant cinematic neon orchid pink
        t.begin_fill()
        t.circle(petal_size, 70)
        t.left(110)
        t.circle(petal_size, 70)
        t.end_fill()
        t.left(30)
    t.penup()

def update_cinematic_bg():
    bg_t.clear()
    mid_t.clear()
    
    # 1. Parallax Ambient Stars
    for s in stars:
        s['x'] -= s['speed']  # Smooth cinematic tracking shot drift left
        if s['x'] < -500:
            s['x'] = 500
            s['y'] = random.randint(-250, 250)
        s['phase'] += 0.03
        alpha = math.floor((math.sin(s['phase']) + 1) * 100) + 55
        bg_t.goto(s['x'], s['y'])
        bg_t.dot(s['size'], f"#{alpha:02x}{alpha:02x}{alpha:02x}")
        
    # 2. Dynamic Cinematic Shooting Stars
    if random.random() < 0.02 and len(shooting_stars) < 3:
        shooting_stars.append({'x': random.randint(-200, 500), 'y': 250, 'len': random.randint(40, 100), 'speed': random.randint(12, 20)})
        
    for ss in shooting_stars[:]:
        ss['x'] -= ss['speed']
        ss['y'] -= ss['speed'] * 0.5  # Angled descent trajectory
        if ss['x'] < -500 or ss['y'] < -250:
            shooting_stars.remove(ss)
        else:
            mid_t.goto(ss['x'], ss['y'])
            mid_t.color("#4facfe")  # Blue cosmic ionization streak trail
            mid_t.pendown()
            mid_t.goto(ss['x'] + ss['len'], ss['y'] + (ss['len'] * 0.5))
            mid_t.penup()

# --- ACT I: THE SPACE DRIFT INTRO (3 Seconds) ---
start_time = time.time()
while time.time() - start_time < 3.0:
    update_cinematic_bg()
    screen.update()
    time.sleep(0.01)

# --- ACT II: THE BIG BANG INTENSING ECLIPSE (Heart Burst) ---
for frame in range(1, 46):
    update_cinematic_bg()
    heart_t.clear()
    progress = frame / 45.0
    # Cinematic cinematic ease-out curve
    scale = (math.sin(progress * math.pi / 2)) * 1.15
    if frame > 35:
        scale -= 0.05 * math.cos((frame - 35) * 0.2) # Fluid shockwave dampening
    draw_heart(heart_t, scale)
    screen.update()
    time.sleep(0.012)

# --- ACT III: THE ROTATIONAL BLOOM SEQUENCE (Flower Rise) ---
for frame in range(1, 61):
    update_cinematic_bg()
    heart_t.clear()
    flower_t.clear()
    
    ratio = frame / 60.0
    # Smooth cubic ease-in-out math for blooming velocity profile
    bloom_curve = 3 * (ratio**2) - 2 * (ratio**3)
    spin = frame * 7
    
    draw_heart(heart_t, 1.0)
    draw_flower(flower_t, bloom_curve, spin)
    screen.update()
    time.sleep(0.012)

# --- ACT IV: THE MYSTERIOUS SPARKLING REVEAL (Writing Phase) ---
# A glowing magic spark orbits down and clears the path for the secret name reveals
particles = []
name_string = "Roushan & Saloni"
char_index = 0
last_char_time = time.time()

angle_tracker = 0
text_revealed_string = ""

while True:
    angle_tracker += 0.04
    update_cinematic_bg()
    heart_t.clear()
    flower_t.clear()
    sparkle_t.clear()
    
    # 1. Rhythmic Organic Engine Pulses
    pulse = 1.0 + 0.03 * math.sin(angle_tracker * 2.0)
    draw_heart(heart_t, pulse)
    
    flower_spin = (angle_tracker * 10) % 360
    draw_flower(flower_t, 1.0, flower_spin)
    
    # 2. Text Character Release Machine (Typewriter system)
    if char_index < len(name_string) and time.time() - last_char_time > 0.15:
        text_revealed_string += name_string[char_index]
        char_index += 1
        last_char_time = time.time()
        
        # Spawn burst sparks whenever a new key character lands on screen
        for _ in range(5):
            particles.append({
                'x': random.randint(-150, 150),
                'y': random.randint(-70, -30),
                'vx': random.uniform(-3, 3),
                'vy': random.uniform(-3, 3),
                'life': 1.0
            })

    # 3. Particle Chemistry Physics Calculations
    for p in particles[:]:
        p['x'] += p['vx']
        p['y'] += p['vy']
        p['life'] -= 0.04
        if p['life'] <= 0:
            particles.remove(p)
        else:
            sparkle_t.goto(p['x'], p['y'])
            # Golden flare transitions
            sparkle_t.dot(int(p['life'] * 6), f"#ffcc00")

    # 4. Cinematic Chromatic Text Blending Effect
    text_t.clear()
    text_t.goto(0, -55)
    
    # Dynamic text color glow phase shifting
    glow_val = math.floor((math.sin(angle_tracker * 3.5) + 1) * 20) + 215
    text_t.color(f"#ff{glow_val:02x}e6")  # Premium Cinematic Platinum-Gold glow
    
    text_t.write(text_revealed_string, align="center", font=("Times New Roman", 32, "bold italic"))
    
    screen.update()
    time.sleep(0.01)

screen.mainloop()
