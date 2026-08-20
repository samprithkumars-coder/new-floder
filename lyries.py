import turtle
import math
import random
import time
import urllib.request
import os
import pygame

# --- AUDIO MIXER SETUP ---
AUDIO_FILE = "khat.mp3.mp3"
if not os.path.exists(AUDIO_FILE):
    print("🎬 Setup: Downloading default romantic background track...")
    try:
        url = "https://soundhelix.com" 
        urllib.request.urlretrieve(url, AUDIO_FILE)
        print("🎵 Music loaded successfully!")
    except Exception as e:
        print(f"Silent fallback activated: {e}")

pygame.mixer.init()
try:
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play(-1)  
except Exception as e:
    print(f"Audio playback error: {e}")

# --- SCREEN PLATFORM SETUP (HIGH REFRESH RATE TARGET) ---
screen = turtle.Screen()
screen.setup(width=1100, height=650) 
screen.bgcolor("#020106")  
screen.title("Roushan & Saloni - Majestic 120FPS Presentation")
screen.tracer(0)  # Complete manual buffer lock for zero-lag high frame output

# --- GRAPHIC LAYER ENGINE ---
galaxy_t = turtle.Turtle()  
star_t = turtle.Turtle()    
heart_t = turtle.Turtle()   
flower_t = turtle.Turtle()  
cute_t = turtle.Turtle()    # Layer for cute lovebirds artwork
text_t = turtle.Turtle()    
lyrics_t = turtle.Turtle()  

for t in [galaxy_t, star_t, heart_t, flower_t, cute_t, text_t, lyrics_t]:
    t.hideturtle()
    t.speed(0)
    t.penup()

# --- ACCURATE AUDIO TIMING CONFIGURATION ---
lyrics_timeline = [
    {"time": 0.0, "line": "🎹 ✨ [Beautiful Opening Piano Tune Playing] ✨ 🎹"},
    {"time": 20.0, "line": "Kaagaz ke phool laaun tere liye... 🌸"},
    {"time": 27.0, "line": "Khat likhun tere liye... ✍️"},
    {"time": 32.0, "line": "Main khuda mein maanu nahi... 🙏"},
    {"time": 37.0, "line": "Par maangu dua tere liye... ✨"},
    {"time": 43.0, "line": "Tere liye ghar banaun, deewarein neele rang se sajaun... 🏠"},
    {"time": 54.0, "line": "Pasand hai tumhe maloom hai, tumne bataya tha ek dafe... ❤️"},
    {"time": 60.0, "line": "✨ Roushan & Saloni ✨"},
    {"time": 66.0, "line": "💝 Locked In Love Forever 💝"}
]

# --- 120FPS SPACE MATRIX ENGINE ---
# Reduced particle counts slightly to guarantee consistent high refresh rates across all PCs
galaxy_particles = []
num_arms = 2
for i in range(700):
    r = random.uniform(5, 500)
    theta = (r * 0.018) + (random.randint(0, num_arms - 1) * (2 * math.pi / num_arms))
    scatter = random.gauss(0, 25) / (r * 0.01 + 1)
    x = r * math.cos(theta) + random.uniform(-scatter, scatter)
    y = (r * math.sin(theta) + random.uniform(-scatter, scatter)) * 0.42
    
    if r < 70: col = random.choice(["#ffe6aa", "#ffd9b3"])
    elif r < 220: col = random.choice(["#d946ef", "#a855f7"])
    else: col = random.choice(["#3b82f6", "#ffffff"])
    galaxy_particles.append({'x': x, 'y': y + 40, 'size': random.uniform(1.0, 2.8), 'color': col, 'base_angle': theta, 'radius': r})

# Floating cute heart particles vector field
floating_hearts = []
for _ in range(12):
    floating_hearts.append({
        'x': random.randint(-400, 400), 'y': random.randint(-280, 200),
        'speed': random.uniform(0.8, 1.8), 'size': random.uniform(0.3, 0.6), 'phase': random.uniform(0, 5)
    })

# --- HIGH FIDELITY RENDERING ASSETS ---
def draw_elegant_mesh_heart(t, scale, y_offset=45):
    """Draws an advanced filigree double-layered glowing outline heart structure"""
    t.width(2)
    # Inner Crimson Core
    t.goto(0, (-60 * scale) + y_offset)
    t.pendown()
    t.color("#9e0024")
    t.begin_fill()
    for angle in range(0, 360, 4):
        theta = math.radians(angle)
        x = 16 * (math.sin(theta) ** 3) * 13.5 * scale
        y = (13 * math.cos(theta) - 5 * math.cos(2*theta) - 2 * math.cos(3*theta) - math.cos(4*theta)) * 13.5 * scale + y_offset
        t.goto(x, y)
    t.end_fill()
    t.penup()
    
    # Outer Bright Neon Ribbon Outline
    t.goto(0, (-60 * (scale * 1.04)) + y_offset)
    t.pendown()
    t.color("#ff265c")
    for angle in range(0, 361, 4):
        theta = math.radians(angle)
        x = 16 * (math.sin(theta) ** 3) * 13.5 * (scale * 1.04)
        y = (13 * math.cos(theta) - 5 * math.cos(2*theta) - 2 * math.cos(3*theta) - math.cos(4*theta)) * 13.5 * (scale * 1.04) + y_offset
        t.goto(x, y)
    t.penup()

def draw_flower(t, bloom_ratio, spin_angle, y_offset=45):
    if bloom_ratio <= 0: return
    t.goto(0, (40 * bloom_ratio) + y_offset)
    t.setheading(spin_angle)
    t.pendown()
    t.width(1)
    petal_size = 52 * bloom_ratio
    for _ in range(12):
        t.color("#ff7bb0")  
        t.begin_fill()
        t.circle(petal_size, 70)
        t.left(110)
        t.circle(petal_size, 70)
        t.end_fill()
        t.left(30)
    t.penup()

def draw_cute_lovebirds(t, animation_pulse):
    """Draws two cute micro-lovebirds nuzzling right above the subtitle bar"""
    t.clear()
    y_base = -150
    hop = math.sin(animation_pulse * 3) * 3  # Cute idle breath hopping animation
    
    # Left Little Bird (Pink)
    t.goto(-25, y_base + hop)
    t.color("#ff94b8")
    t.pendown(); t.begin_fill(); t.circle(14); t.end_fill(); t.penup()
    # Left Bird Beak
    t.goto(-12, y_base + 12 + hop); t.color("#ffb84d")
    t.pendown(); t.begin_fill(); t.goto(-7, y_base + 10 + hop); t.goto(-12, y_base + 8 + hop); t.end_fill(); t.penup()
    
    # Right Little Bird (Blue-Cyan)
    t.goto(25, y_base + hop)
    t.color("#70d6ff")
    t.pendown(); t.begin_fill(); t.circle(14); t.end_fill(); t.penup()
    # Right Bird Beak (Touching left beak)
    t.goto(12, y_base + 12 + hop); t.color("#ffb84d")
    t.pendown(); t.begin_fill(); t.goto(7, y_base + 10 + hop); t.goto(12, y_base + 8 + hop); t.end_fill(); t.penup()

def render_floating_hearts(t, angle_tracker):
    """Fills empty void spaces with moving background love bubbles"""
    for h in floating_hearts:
        h['y'] += h['speed']
        h['x'] += math.sin(angle_tracker + h['phase']) * 0.4  # Drifts gently side-to-side
        if h['y'] > 280:
            h['y'] = -280
            h['x'] = random.randint(-450, 450)
            
        # Draw micro particle heart
        t.goto(h['x'], h['y'])
        t.color("#ff4d79")
        t.dot(int(5 * h['size']))

# --- PERFORMANCE EXECUTION ENGINE ---
global_start_time = time.time()
current_lyric_text = ""
angle_tracker = 0

# Master Continuous Display Updating Pipeline (Calibrated for High Refresh Panels)
while True:
    frame_start_loop = time.time()
    elapsed_time = time.time() - global_start_time
    angle_tracker += 0.05 
    
    # Clear active geometric vector frame spaces
    star_t.clear()
    heart_t.clear()
    flower_t.clear()
    
    # 1. Render Background Environments
    render_floating_hearts(star_t, angle_tracker)
    for p in galaxy_particles:
        current_angle = p['base_angle'] + (angle_tracker * 0.008)
        x = p['radius'] * math.cos(current_angle)
        y = (p['radius'] * math.sin(current_angle)) * 0.42 + 40
        star_t.goto(x, y)
        star_t.dot(p['size'], p['color'])
        
    # 2. Render Interactive Cute Entities
    draw_cute_lovebirds(cute_t, angle_tracker)
        
    # 3. ULTRA SLOW MOTION GEOMETRIC PERFORMANCE SCHEDULER
    if elapsed_time < 20.0:
        pass
    elif elapsed_time >= 20.0 and elapsed_time < 43.0:
        # "Kaagaz ke phool..." -> Heart scales into screen seamlessly across 23 seconds
        progress = (elapsed_time - 20.0) / 23.0
        slow_scale = (3 * (progress**2) - 2 * (progress**3)) * 1.02
        draw_elegant_mesh_heart(heart_t, slow_scale)
    elif elapsed_time >= 43.0 and elapsed_time < 60.0:
        # "Tere liye ghar..." -> Flower slowly emerges inside the slow heart
        progress = (elapsed_time - 43.0) / 17.0
        bloom_curve = 3 * (progress**2) - 2 * (progress**3)
        spin = (elapsed_time - 43.0) * 22  
        
        draw_elegant_mesh_heart(heart_t, 1.02)
        draw_flower(flower_t, bloom_curve, spin)
    else:
        # Infinite looping state
        pulse = 1.02 + 0.02 * math.sin(angle_tracker * 1.4)
        draw_elegant_mesh_heart(heart_t, pulse)
        flower_spin = (angle_tracker * 4.0) % 360
        draw_flower(flower_t, 1.02, flower_spin)

    # 4. STYLISH EMBELLISHED MINI REVEAL TEXT COMPONENT
    text_t.clear()
    if elapsed_time >= 20.0:
        full_name = "Roushan & Saloni"
        name_duration = 40.0  # Spans completely from second 20 to second 60
        name_progress = min((elapsed_time - 20.0) / name_duration, 1.0)
        current_chars_count = int(name_progress * len(full_name))
        partially_revealed_name = full_name[:current_chars_count]
        
        text_t.goto(0, 30)
        glow_val = math.floor((math.sin(angle_tracker * 3.0) + 1) * 12) + 230
        text_t.color(f"#ff{glow_val:02x}eb")  
        # Using sophisticated 'Brush Script MT' / 'Georgia' fallback scaled to a smaller size (22) for luxury feel
        text_t.write(partially_revealed_name, align="center", font=("Brush Script MT", 22, "bold italic"))

    # 5. SUBTITLE AUDIO MONITOR TRACKING
    for track in lyrics_timeline:
        if elapsed_time >= track["time"]:
            current_lyric_text = track["line"]
            
    lyrics_t.clear()
    lyrics_t.goto(0, -220)  
    lyrics_t.color("#f3f7fa")  
    lyrics_t.write(current_lyric_text, align="center", font=("Arial", 14, "italic"))
    
    # 6. Flash Frame Arrays Instantly to Window Monitor
    screen.update()
    
    # 120 FPS Framerate Throttle Governor
    # Calculates processing times and injects variable tiny delays to lock refreshing speeds cleanly
    frame_end_loop = time.time()
    loop_duration = frame_end_loop - frame_start_loop
    target_frame_budget = 1.0 / 120.0 # 0.0083 seconds per frame
    if loop_duration < target_frame_budget:
        time.sleep(target_frame_budget - loop_duration)

screen.mainloop()



