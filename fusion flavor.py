from flask import Flask, request
from openai import OpenAI

# 🔑 PASTE YOUR OPENAI API KEY BELOW
client = OpenAI(api_key="sk-your_actual_openai_api_key_here")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        ingredients = request.form.get("ingredients")
        cuisine = request.form.get("cuisine")

        prompt = f"""
        Create a professional blog-style recipe.

        Ingredients: {ingredients}
        Cuisine: {cuisine}

        Include:
        - Catchy recipe title
        - Short introduction
        - Ingredients list
        - Step-by-step cooking instructions
        - Cooking tips
        - Serving suggestions
        """

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.8
            )

            recipe = response.choices[0].message.content

        except Exception as e:
            recipe = f"Error generating recipe: {e}"

        return f"""
        <h1>Flavor Fusion 🍲</h1>
        <div style="white-space: pre-wrap; font-family: Arial;">
        {recipe}
        </div>
        <br><br>
        <a href="/">Generate Another Recipe</a>
        """

    return """
    <h1>Flavor Fusion 🍲 - AI Recipe Blog</h1>
    <form method="POST">
        <label><b>Enter Ingredients:</b></label><br>
        <input type="text" name="ingredients" required style="width:300px;"><br><br>

        <label><b>Enter Cuisine:</b></label><br>
        <input type="text" name="cuisine" required style="width:300px;"><br><br>

        <button type="submit">Generate Recipe</button>
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)