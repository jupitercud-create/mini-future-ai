from openai import OpenAI

# Create client
client = OpenAI(api_key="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")


def run_ai(topic):
    try:
        # Step 1 - Research
        research = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a research expert"},
                {"role": "user", "content": f"Research about {topic}"}
            ]
        )

        research_text = research.choices[0].message.content

        # Step 2 - Analysis
        analysis = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a data analyst"},
                {"role": "user", "content": f"Analyze this:\n{research_text}"}
            ]
        )

        analysis_text = analysis.choices[0].message.content

        # Step 3 - Prediction
        prediction = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a future predictor"},
                {"role": "user", "content": f"Predict future based on:\n{analysis_text}"}
            ]
        )

        final_result = prediction.choices[0].message.content

        return final_result

    except Exception as e:
        return f"Error: {str(e)}"