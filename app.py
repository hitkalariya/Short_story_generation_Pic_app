import streamlit as st
from transformers import pipeline

# Load the model with caching
@st.cache(allow_output_mutation=True)
def load_model():
    model = pipeline('text-generation', model='gpt2')
    return model

story_generator = load_model()

st.title('Interactive Short-Story Creator')

# Genre selection
genre = st.selectbox(
    "Choose the genre of your story:",
    ('Fantasy', 'Sci-Fi', 'Mystery', 'Horror', 'Adventure', 'Romance')
)

# Additional inputs for a more tailored story
character = st.text_input("Enter a main character name:")
setting = st.text_input("Enter a setting (e.g., a magical forest, a spaceship):")
user_input = st.text_area("Start your story here...", "Once upon a time")

# Advanced configuration options
max_length = st.slider("Select the length of the story continuation:", 100, 1000, 500)
temperature = st.slider("Adjust creativity of the story:", 0.7, 1.5, 1.0)

if st.button('Generate Story Continuation'):
    with st.spinner('AI is writing the story...'):
        # Improved prompt construction with user inputs
        prompt = f"Genre: {genre}. Main character: {character}. Setting: {setting}. Begin the story with: '{user_input}'"
        
        try:
            generated_story = story_generator(prompt, max_length=max_length, temperature=temperature)[0]['generated_text']
            st.text_area("Here's the continuation of your story:", generated_story, height=250)

            # Show word and character count
            word_count = len(generated_story.split())
            char_count = len(generated_story)
            st.write(f"**Word count:** {word_count} | **Character count:** {char_count}")

            # Genre-specific writing tips
            genre_tips = {
                'Fantasy': "Tip: Use vivid descriptions to bring magical worlds to life!",
                'Sci-Fi': "Tip: Imagine future technology and its impact on society.",
                'Mystery': "Tip: Drop subtle clues and red herrings for suspense.",
                'Horror': "Tip: Build tension with atmosphere and pacing.",
                'Adventure': "Tip: Keep the pace brisk and the stakes high!",
                'Romance': "Tip: Focus on emotional development and chemistry."
            }
            st.info(genre_tips.get(genre, "Let your creativity flow!"))

            # Simple story summary (first 1-2 sentences)
            summary = '. '.join(generated_story.split('. ')[:2]) + ('.' if not generated_story.strip().endswith('.') else '')
            st.markdown(f"**Story Summary:** {summary}")

            # Download option
            st.download_button(
                label="Download Story as .txt",
                data=generated_story,
                file_name="generated_story.txt",
                mime="text/plain"
            )
        except Exception as e:
            st.error(f"Error generating story: {str(e)}")

# Collecting user feedback
feedback = st.text_area("Feedback on the generated story:", "")
if st.button('Submit Feedback'):
    st.write("Thanks for your feedback!")
