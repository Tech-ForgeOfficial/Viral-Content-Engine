import streamlit as st
import random

# Page config
st.set_page_config(
    page_title="RishiForge - Viral Content Engine",
    page_icon="🔥",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #888;
        margin-bottom: 2rem;
    }
    .output-section {
        background: #1a1a1a;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #4ECDC4;
    }
    .title-option {
        background: #2a2a2a;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 5px;
        border-left: 3px solid #FF6B6B;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4);
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Content templates database
TITLE_TEMPLATES = {
    "Motivational": [
        "Why {topic} Will Change Your Life in 30 Days",
        "The {topic} Secret Nobody Tells You About",
        "{topic}: What Successful People Do Differently",
        "I Tried {topic} for 21 Days - Here's What Happened",
        "The Brutal Truth About {topic} Nobody Wants to Hear"
    ],
    "Dark Psychology": [
        "The {topic} Trick That Manipulates Everyone",
        "How {topic} Controls Your Mind Without You Knowing",
        "The Dark Side of {topic} They Don't Want You to See",
        "{topic}: The Psychological Weapon Nobody Talks About",
        "Why {topic} is More Dangerous Than You Think"
    ],
    "Sigma": [
        "Why Sigma Males Master {topic} While Others Fail",
        "{topic}: The Sigma Male Advantage Explained",
        "How {topic} Separates Alphas from Sigmas",
        "The {topic} Rule Every Sigma Male Knows",
        "Sigma Males Use {topic} to Stay on Top - Here's How"
    ],
    "Educational": [
        "The Science Behind {topic} - Explained Simply",
        "5 Facts About {topic} You Didn't Learn in School",
        "Understanding {topic}: A Complete Breakdown",
        "What Everyone Gets Wrong About {topic}",
        "{topic} Explained in 60 Seconds"
    ]
}

VISUAL_HOOKS = {
    "Motivational": [
        "Open with a close-up of a determined face, eyes focused. Quick cuts of clock ticking. Text overlay appears: 'Most people quit here.' Then smash cut to success montage.",
        "Start with a black screen, then sudden flash to intense workout/grind footage. Bold white text slams onto screen: 'This changes everything.' Fast zoom into eyes.",
        "Begin with slow-motion failure clip, then freeze frame. Red 'X' appears. Text: 'Until I discovered this...' Cut to transformation reveal."
    ],
    "Dark Psychology": [
        "Open with unsettling close-up of eyes staring at camera. Screen glitches. Dark text appears: 'They're doing this to you right now.' Fade to black and snap back.",
        "Start with ordinary social scene, then zoom into person's face with X-ray effect showing 'brain' overlay. Text: 'Here's what they're really thinking.'",
        "Black screen with white noise audio. Sudden cut to face in shadow. Text overlay: 'This controls 90% of people.' Dramatic reveal with red lighting."
    ],
    "Sigma": [
        "Open with lone figure walking away from crowd in slow-motion. Text overlay: 'While everyone else...' Cut to sigma face, direct eye contact. 'Sigmas do this.'",
        "Start with chaotic party/social scene. Zoom out to reveal sigma watching from distance, arms crossed. Text: 'Notice the difference?' Sharp cut to sigma close-up.",
        "Black background, single spotlight on face. No expression. Text appears word by word: 'Silent. Focused. Unstoppable.' Quick cuts of sigma activities."
    ],
    "Educational": [
        "Open with animated brain graphic, neurons firing. Zoom into specific area. Text: 'This is what happens when...' Cut to real-world demonstration.",
        "Start with common misconception shown as text. Big red X slashes through it. Text: 'Actually...' Cut to scientific visualization or demonstration.",
        "Begin with split-screen: 'What you think' vs 'Reality'. Quick facts flash on screen. Zoom into one fact. 'Let me explain...'"
    ]
}

SCRIPT_TEMPLATES = {
    "Motivational": """Listen up. {topic} isn't optional anymore, it's survival.

While everyone's sleeping in, making excuses, you're out here grinding. {topic} separates the winners from the losers.

Here's the truth: every successful person masters {topic}. Not because it's easy, but because it's necessary.

You want results? Start with {topic}. Stay consistent for 30 days. Watch your life transform.

No more excuses. {topic} is your weapon. Use it or get left behind. Your choice.""",
    
    "Dark Psychology": """Want to know what controls you? {topic}.

Right now, someone's using {topic} to influence your decisions. Your purchases. Your beliefs. Even your emotions.

Here's how it works: {topic} triggers subconscious patterns in your brain. You think you're in control, but you're not.

The scariest part? Once you see {topic} everywhere, you can't unsee it.

Brands use it. Politicians use it. That friend who always gets their way? They use it too.

{topic} is the hidden game everyone's playing. Now you know the rules.""",
    
    "Sigma": """While everyone's seeking attention, sigmas master {topic} in silence.

Here's what separates sigmas from the rest: {topic} isn't about proving anything to anyone. It's about personal excellence.

Alphas need validation. Betas follow the crowd. Sigmas? They optimize {topic} for themselves.

No social media flexing. No loud announcements. Just pure, focused execution of {topic}.

That's the sigma advantage. They understand {topic} on a deeper level while others are still talking about it.

Master {topic} alone. Rise above the noise.""",
    
    "Educational": """Let's break down {topic} in the simplest way possible.

Most people misunderstand {topic} completely. Here's what actually happens:

{topic} works through a specific process. First, the initial trigger occurs. Then, the response mechanism activates. Finally, the result manifests.

Scientists have studied {topic} for decades. The data shows three key factors that determine outcomes.

Understanding {topic} gives you an advantage. You can predict patterns. You can optimize results. You can make better decisions.

Bottom line: {topic} isn't random. It's a system you can learn and apply."""
}

HASHTAG_DATABASE = {
    "Motivational": ["#motivation", "#mindset", "#success", "#grind", "#discipline", "#hustle", "#growth", "#winning", "#goals", "#inspiration"],
    "Dark Psychology": ["#psychology", "#darkpsychology", "#manipulation", "#mindcontrol", "#influence", "#persuasion", "#sigma", "#truth", "#awareness", "#reality"],
    "Sigma": ["#sigma", "#sigmamale", "#sigmarule", "#alpha", "#masculine", "#independent", "#grindset", "#solitude", "#selfimprovement", "#power"],
    "Educational": ["#education", "#learning", "#knowledge", "#science", "#facts", "#explained", "#tutorial", "#howto", "#smart", "#brain"]
}

# Header
st.markdown('<h1 class="main-header">🔥 Rishi X TechForge Viral Content Engine</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Transform any topic into a viral video package - No AI Required!</p>', unsafe_allow_html=True)

# Sidebar inputs
with st.sidebar:
    st.header("⚙️ Configuration")
    
    topic = st.text_input(
        "📝 Video Topic",
        placeholder="e.g., Discipline, Stoicism, Focus...",
        help="Enter a single word or short phrase"
    )
    
    tone = st.selectbox(
        "🎭 Content Tone",
        ["Motivational", "Dark Psychology", "Sigma", "Educational"]
    )
    
    st.divider()
    
    generate_btn = st.button("🚀 Generate Viral Content", type="primary")
    
    st.divider()
    st.caption("💡 100% Template-Based • No API Required • Instant Results")

# Main content area
if not topic:
    st.info("👈 Enter a topic in the sidebar to generate content")
    st.markdown("""
    ### How It Works:
    1. **Enter your topic** (e.g., Discipline, Confidence, Money)
    2. **Choose your tone** (Motivational, Dark Psychology, Sigma, Educational)
    3. **Click Generate** - Get instant viral content package
    
    ### What You Get:
    - ✅ 3 High-CTR clickbait titles
    - ✅ Detailed visual hook for first 3 seconds
    - ✅ Complete 100-word script
    - ✅ 5 Trending hashtags
    
    **No AI. No API Keys. Just pure viral formulas!**
    """)
else:
    if generate_btn:
        # Generate titles
        title_templates = random.sample(TITLE_TEMPLATES[tone], 3)
        titles = [template.format(topic=topic.title()) for template in title_templates]
        
        # Generate visual hook
        visual_hook = random.choice(VISUAL_HOOKS[tone])
        
        # Generate script
        script = SCRIPT_TEMPLATES[tone].format(topic=topic.title())
        
        # Generate hashtags
        hashtags = random.sample(HASHTAG_DATABASE[tone], 5)
        
        # Display results
        st.success("✅ Your viral content package is ready!")
        
        # Titles Section
        st.markdown("### 🎯 Viral Title Options")
        st.markdown('<div class="output-section">', unsafe_allow_html=True)
        for i, title in enumerate(titles, 1):
            st.markdown(f'<div class="title-option"><strong>Option {i}:</strong> {title}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Visual Hook Section
        st.markdown("### 🎥 Visual Hook (First 3 Seconds)")
        st.markdown('<div class="output-section">', unsafe_allow_html=True)
        st.markdown(visual_hook)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Script Section
        st.markdown("### 📜 The Script")
        st.markdown('<div class="output-section">', unsafe_allow_html=True)
        st.markdown(script)
        word_count = len(script.split())
        st.caption(f"Word count: {word_count} words")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Hashtags Section
        st.markdown("### 🏷️ Viral Hashtags")
        st.markdown('<div class="output-section">', unsafe_allow_html=True)
        hashtag_string = " ".join(hashtags)
        st.code(hashtag_string, language=None)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download option
        st.divider()
        full_content = f"""VIRAL CONTENT PACKAGE - {topic.upper()}
{'='*50}

TITLES:
{chr(10).join([f"{i}. {t}" for i, t in enumerate(titles, 1)])}

VISUAL HOOK:
{visual_hook}

SCRIPT:
{script}

HASHTAGS:
{hashtag_string}

Generated by Rishi X TechForge Viral Content Engine
"""
        st.download_button(
            label="📥 Download Complete Package",
            data=full_content,
            file_name=f"viral_content_{topic.replace(' ', '_').lower()}.txt",
            mime="text/plain"
        )
        
        # Regenerate button
        if st.button("🔄 Generate Different Variations"):
            st.rerun()

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        Made with 🔥 by <strong>Rishi X TechForge</strong> | Template-Based • No AI Required
    </div>
""", unsafe_allow_html=True)