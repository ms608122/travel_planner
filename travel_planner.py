#File: travel_planner.py
#Name: McKenzie Searcy
#Date: 11-05-2025
#Class: CS3560

import os
from google import genai
from google.genai import types

def suggest_destinations(region: str) -> list[str]:
    """give a few places in a region."""
    print("tool: suggest_destinations")
    if region.lower() == "europe":
        return ["Paris", "Barcelona", "Munich"]
    if region.lower() == "caribbean":
        return ["Bahamas", "Jamaica", "Barbados"]
    return ["New York", "Los Angeles", "Chicago"]

def estimate_budget(days: int, style: str) -> str:
    """fake budget estimator."""
    print("tool: estimate_budget")
    base = 120 * days #adjusts cost depending on the travel style 
    if style == "luxury":
        base *= 3
    elif style == "budget":
        base *= 0.7
    return f"Estimated budget for {days} days ({style}): ${int(base)}"

def pack_list(climate: str) -> list[str]:
    """returning a packing list based on climate."""
    print("tool: pack_list")
    if climate.lower() == "warm":
        return ["tank tops", "shorts", "sunscreen", "sunglasses", "flip flops"]
    if climate.lower() == "cold":
        return ["coat", "gloves", "scarf", "uggs", "hand warmers"]
    return ["regular clothes", "toiletries", "charger"] #if you don't know the weather, this is the default list 

def fake_flight_status(flight_number: str) -> str:
    """flight status tool (mock)."""
    print("tool: fake_flight_status")
    return f"Flight {flight_number} is ON TIME (mock data)."

def local_phrases(language: str) -> list[str]:
    """basic phrases."""
    print("tool: local_phrases")
    if language.lower() == "spanish":
        return ["Hola", "Gracias", "¿Dónde está el baño?", "¿Cómo estás?"]
    return ["Hello", "Thank you", "Where is the toliet?"]

client = genai.Client() #needs GEMINI_API_KEY in enviornment 
TEXT_MODEL = "gemini-2.5-flash"

#tells model which tools it can use 
config = types.GenerateContentConfig(
    tools=[
        suggest_destinations,
        estimate_budget,
        pack_list,
        fake_flight_status,
        local_phrases,
    ]
)

USER_NAME = "McKenzie" #some personalization 
HOME_CITY = "Athens, Ohio"

def plan_trip():
    user_msg = ( #prompt to send the model 
        f"Hello, my name is {USER_NAME}. I live in {HOME_CITY}."
        "I want to travel to somewhere warm in the Caribbean for 4 days, "
        "tell me 3 destination ideas, estimate the budget for 'budget' style, "
        "and tell me some basic phrases in Spanish."
    )
    resp = client.models.generate_content(
        model=TEXT_MODEL,
        contents=user_msg,
        config=config,
    )
    print("TRAVEL PLANNER SAYS:")
    print(resp.text)

def identify_landmark(image_path: str):
    """
    user gives photo, example: Eiffle tower -> model tries to describe it.
    """
    with open(image_path, "rb") as f:
        img_bytes = f.read()

    resp = client.models.generate_content(
        model=TEXT_MODEL,
        contents=[
            "what place or landmark is in this travel photo? describe it.",
            types.Part.from_bytes(img_bytes, mime_type="image/jpeg"),
        ],
    )
    print("IMAGE RESULT:")
    print(resp.text)

def make_travel_image():
    """
    ask Gemini to make a travel style image and save it
    """
    try:
        resp = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents="a tropical beach with palm trees and clear blue water, in a travel poster style",
            config=types.GenerateContentConfig(
                response_modalities=["IMAGE"],
                image_config=types.ImageConfig(aspect_ratio="1:1"),
            ),
        )

        for part in resp.parts:
            if part.inline_data:
                img = part.as_image()
                img.save("tropical_trip.png")
                print("saved tropical_trip.png")

    except Exception as e:

        print("could not generate image:", e)
        return



    for part in resp.parts:
        if part.inline_data:
            img = part.as_image()
            img.save("tropical_trip.png")
            print("saved tropical_trip.png")

if __name__ == "__main__":

    plan_trip() #run text
    make_travel_image() #try the image part 

#TO RUN
#make sure ur in Desktop folder 
#export GEMINI_API_KEY="NEW_KEY_HERE"
#python3 travel_planner.py
    

#image blocked by Google's limits???