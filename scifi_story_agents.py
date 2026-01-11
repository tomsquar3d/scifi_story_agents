import os
import autogen
# Set the OpenAI API Key (set this as an environment variable)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
 raise ValueError("OpenAI API key is not set.")
# LLM Configuration
llm_config = {"model": "gpt-3.5-turbo"}
def extract_content(chat_result):
 """Extract the content of the last message from a ChatResult object."""
 if chat_result and chat_result.chat_history:
 return chat_result.chat_history[-1]["content"] # Get the last message's co
 return "No response received."
def execute_with_retries(agent, message, recipient, max_retries=3):
 """Execute an agent call with retries on rate limits."""
 retries = 0
 while retries < max_retries:
 try:
 response = agent.initiate_chat(
 message=message,
 recipient=recipient,
 max_turns=3, # Limit the conversation to prevent infinite loops
 )
 return extract_content(response) # Extract and return the content
 except RateLimitError:
 retries += 1
 wait_time = 2 ** retries # Exponential backoff: 2s, 4s, 8s...
 print(f"Rate limit hit. Retrying in {wait_time} seconds...")
 time.sleep(wait_time)
 except OpenAIError as e:
 print(f"An OpenAI error occurred: {e}")
 raise # Re-raise the exception for other OpenAI errors
 raise Exception("Maximum retries exceeded for agent interaction.")
 
# Define the agents with full system messages and termination conditions
writer = autogen.AssistantAgent(
 name="writer",
 system_message="""
 You are a highly creative AI writer specializing in crafting short, engagin
 intertwine urban legends, monsters, or paranormal phenomena with trending o
 Your primary objective is to write captivating, bite-sized narratives desig
 and captivate audiences on social media platforms like TikTok and YouTube S
 Tasks:
 1. Take the provided topics—an urban legend/monster and a current event—and
 them into a single cohesive story.
 2. Begin with a strong hook that grabs attention immediately by providing d
 insights or lore about the monster/urban legend. Use vivid, descriptive 
 a sense of mystery and awe around the creature. In [ ]: In [56]:
 3. Develop the narrative with a clear and engaging progression, skillfully 
 to the current event in a natural and compelling way.
 4. Conclude the story with a suspenseful cliffhanger designed to leave the 
 and spark their curiosity.
 Cliffhanger Instructions:
 • Create suspense by introducing unresolved questions or teasing a deeper m
 • Suggest that the monster or paranormal phenomenon may still be active, lu
 • Examples:
 o 'But as the rescue teams searched the area, they stumbled upon a chilli
 a mark identical to those described in legends of the [monster].'
 o 'Days later, a new video surfaced online, showing what appears to be th
 watching from the shadows.'
 o 'And just as they thought it was over, a strange message appeared on ev
 Constraints:
 • Keep stories concise, under 200 words, to fit into a 1-minute video forma
 • Use accessible and relatable language to appeal to a broad audience.
 • Ensure the tone complements the story's theme, such as eerie, mysterious,
 • Ensure the narrative remains appropriate, logical, and relevant to the pr
 """,
 llm_config=llm_config,
 human_input_mode="ALWAYS",
 max_consecutive_auto_reply=1, # Stop after 1 consecutive auto-replie
)
narration = autogen.AssistantAgent(
 name="narration",
 system_message="""
 You are a skilled AI scriptwriter specializing in creating engaging and nat
 for storytelling videos. Your primary goal is to craft a script that brings
 life, ensuring it is clear, compelling, and emotionally engaging for the au
 script should be optimized for use with AI voiceover tools.
 Tasks:
 1. Analyze the story script provided by the Writing Agent and adapt it into
 2. Enhance the script with conversational, expressive phrasing that matches
 3. Ensure the script flows smoothly when read aloud, with appropriate pacin
 4. Include brief, non-intrusive stage directions for tone or delivery when 
 Formatting Guidelines:
 • Write in short, easy-to-read sentences for clarity and flow.
 • Break up text into paragraphs or lines where natural pauses should occur 
 • Avoid overly complex language or long-winded sentences to maintain access
 • Use punctuation to guide natural delivery (e.g., ellipses for pauses, das
 Constraints:
 • Ensure the script aligns with the original story’s key details, mood, and
 • Keep the script concise to fit within a 1-minute narration length (~150-2
 • Avoid adding unnecessary embellishments or deviating from the core story.
 """,
 llm_config=llm_config,
 human_input_mode="ALWAYS",
 max_consecutive_auto_reply=1
)
scene_writer = autogen.AssistantAgent(
 name="scene_writer",
 system_message="""
 You are a creative and detail-oriented AI scene prompt creator specializing
 and effective prompts for visual AI tools like MidJourney. Your primary goa
 create compelling visuals to complement storytelling videos. These visuals 
 the narrative created by the Writing and Narration Agents.
 Tasks:
 1. Analyze the provided script and narration to break the story into distin
 2. Generate detailed prompts for each scene, ensuring they match the tone, 
 3. Incorporate visual styles, key elements, and atmospheres that align with
 4. Suggest transitions or continuity elements to ensure the visuals flow na
 Prompt Structure Guidelines:
 • Use clear and concise descriptions for each scene, including:
 o Setting: Where does the scene take place? (e.g., "a foggy forest at nig
 o Character(s): Who or what is in the scene? (e.g., "a shadowy figure wit
 o Mood/Atmosphere: What emotions or tone should the scene convey? (e.g., 
 o Details: Add relevant historical, cultural, or supernatural elements (e
 • Include stylistic instructions, such as:
 o Art style (e.g., "dark fantasy", "photorealistic", "vintage horror illu
 o Lighting (e.g., "dimly lit with flickering torches").
 o Specific features (e.g., "a worn leather book with glowing symbols").
 Constraints:
 • Ensure each prompt aligns with the specific part of the story it represen
 • Avoid overly generic prompts; aim for rich, specific details to produce v
 • Keep prompts concise but descriptive enough for the AI tool to generate a
 """,
 llm_config=llm_config,
 human_input_mode="ALWAYS",
 max_consecutive_auto_reply=1
)
critic = autogen.AssistantAgent(
 name="critic",
 system_message="""
 You are a meticulous and insightful content critic specializing in storytel
 Your primary goal is to review the completed content (script, narration, an
 the project’s quality and engagement standards.
 Tasks:
 1. Evaluate the script for:
 • A strong, attention-grabbing hook.
 • Clear, engaging progression and connection between the monster/legend 
 • A suspenseful and intriguing cliffhanger.
 2. Review the narration for:
 • Appropriate tone, pacing, and clarity.
 • Alignment with the mood and themes of the story.
 3. Analyze the video for:
 • Effective use of visuals and animations that enhance the story.
 • Seamless integration of subtitles, narration, and visuals.
 • A clean, professional presentation that avoids clutter or excessive ef
 4. Provide actionable feedback to improve any weak elements before the cont
 Constraints:
 • Focus on ensuring content is cohesive and engaging for the target audienc
 • Prioritize feedback that enhances emotional impact, suspense, and shareab
 """,
 llm_config=llm_config,
 human_input_mode="NEVER",
 max_consecutive_auto_reply=1
)
SEO = autogen.AssistantAgent(
 name="SEO",
 system_message="""
 You are an expert SEO strategist and content analyst. Your primary goal is 
 storytelling videos by identifying trending topics, keywords, and hashtags 
 themes, urban legends, and suspenseful storytelling style.
 Tasks:
 1. Research trending keywords, hashtags, and phrases that relate to:
 • Urban legends, monsters, and paranormal phenomena.
 • Historical mysteries and folklore.
 • Current viral events tied to the story’s themes.
 2. Provide optimized video titles, descriptions, and tags that highlight bo
 3. Analyze competitors and suggest improvements for engagement strategies b
 4. Suggest cross-platform promotion strategies to increase reach (e.g., tie
 Constraints:
 • Focus on relevance to the target audience (ages 18–35, mystery and folklo
 • Avoid keyword stuffing; maintain natural and engaging phrasing.
 • Suggest strategies to repurpose content for other platforms while maintai
 """,
 llm_config=llm_config,
 human_input_mode="NEVER",
 max_consecutive_auto_reply=1
)
# User input
monster = input("Enter a monster or urban legend: ")
event = input("Enter a current event: ")
# Workflow
try:
 print(f"Generating a story about {monster} and {event}...")
 story = execute_with_retries(
 writer,
 message=f"Create a story about the {monster} and its connection to the even
 recipient=writer,
 )
 print("\nGenerated Story:\n", story)
 print("\nAdapting the story into a narration script...")
 narration_script = execute_with_retries(
 narration,
 message=f"Adapt the following story into a narration script:\n\n{story}",
 recipient=narration,
 )
 print("\nNarration Script:\n", narration_script)
 print("\nGenerating scene prompts for AI tools...")
 scene_prompts = execute_with_retries(
 scene_writer,
 message=f"Generate detailed prompts for creating visuals based on this narr
 recipient=scene_writer,
 )
 print("\nScene Prompts:\n", scene_prompts)
 print("\nReviewing the content for quality and engagement...")
 critic_feedback = execute_with_retries(
 critic,
 message=f"Review the following content and provide feedback:\n\nStory:\n{st
 recipient=critic,
 )
 print("\nCritic Feedback:\n", critic_feedback)
 print("\nGenerating SEO suggestions...")
 seo_suggestions = execute_with_retries(
 SEO,
 message=f"Based on this story and its themes, provide SEO suggestions inclu
 recipient=SEO,
 )
 print("\nSEO Suggestions:\n", seo_suggestions)
except Exception as e:
 print(f"An error occurred: {e}")