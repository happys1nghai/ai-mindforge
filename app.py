import streamlit as st
import openai
import requests
from datetime import datetime

class AITrendApp:
    def __init__(self):
        # AI-Powered Personal Growth Companion
        st.set_page_config(page_title="MindForge: AI Personal Development Tracker", page_icon="🧠")
        
    def generate_insights(self, goals, challenges):
        """Generate personalized development insights using AI"""
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a personal development coach"},
                    {"role": "user", "content": f"Help me strategize for these goals: {goals}. My current challenges are: {challenges}"}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating insights: {str(e)}"
    
    def track_progress(self, goals):
        """Create a progress tracking mechanism"""
        progress = {}
        for goal in goals:
            progress[goal] = st.slider(f"Progress for '{goal}'", 0, 100, 0)
        return progress
    
    def main(self):
        st.title("🧠 MindForge: AI Personal Development Companion")
        
        # Goal Setting
        st.header("Set Your Personal Development Goals")
        goals = st.text_area("Enter your top 3 personal/professional goals (comma-separated)")
        challenges = st.text_area("What challenges are you facing?")
        
        if st.button("Generate Personal Development Insights"):
            if goals and challenges:
                insights = self.generate_insights(goals, challenges)
                st.success("🔮 AI-Generated Insights:")
                st.write(insights)
        
        # Progress Tracking
        st.header("Track Your Progress")
        goal_list = [g.strip() for g in goals.split(',') if g.strip()]
        progress = self.track_progress(goal_list)
        
        # Visualization
        st.header("Your Development Journey")
        for goal, prog in progress.items():
            st.progress(prog)
            if prog == 100:
                st.balloons()
        
        # Motivation Section
        st.header("Daily Motivation")
        motivation_api = requests.get("https://api.quotable.io/random")
        if motivation_api.status_code == 200:
            quote = motivation_api.json()
            st.write(f"📜 \"{quote['content']}\" - {quote['author']}")

if __name__ == "__main__":
    app = AITrendApp()
    app.main()