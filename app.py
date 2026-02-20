import os
import gradio as gr
from openai import OpenAI


# ==============================
# 1️⃣ Load API Key Securely
# ==============================

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError("API key not found. Set OPENROUTER_API_KEY in environment variables.")


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)


# ==============================
# 2️⃣ Email Generator Function
# ==============================

def generate_email(recipient, subject, body_description, tone):
    try:
        system_prompt = """
You are a professional assistant that writes clear, structured, and formal email letters.

The email must include:
- Proper greeting
- Clear body
- Polite closing
- Professional signature placeholder
"""

        user_prompt = f"""
Recipient: {recipient}
Subject: {subject}
Tone: {tone}
Main Request / Description: {body_description}

Write the complete email.
"""

        response = client.chat.completions.create(
            model="deepseek/deepseek-chat",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error occurred: {str(e)}"


# ==============================
# 3️⃣ Gradio UI
# ==============================

with gr.Blocks() as demo:
    gr.Markdown("## 🤖 AI Email Writer")

    recipient = gr.Textbox(
        label="Recipient Name",
        placeholder="Example: HR Department"
    )

    subject = gr.Textbox(
        label="Email Subject",
        placeholder="Example: Request for Reference Letter"
    )

    body_description = gr.Textbox(
        label="Main Request Description",
        placeholder="Describe clearly what you want...",
        lines=5
    )

    tone = gr.Dropdown(
        choices=["Formal", "Very Formal"],
        value="Formal",
        label="Tone"
    )

    output_email = gr.Textbox(
        label="Generated Email",
        lines=12
    )

    submit_btn = gr.Button("Generate Email")

    submit_btn.click(
        fn=generate_email,
        inputs=[recipient, subject, body_description, tone],
        outputs=output_email
    )


if __name__ == "__main__":
    demo.launch()