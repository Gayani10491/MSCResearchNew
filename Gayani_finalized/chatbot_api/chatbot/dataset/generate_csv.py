import yaml

# Define the dataset in a structured Python dictionary
data = {
    "version": "3.1",
    "nlu": [
        {
            "intent": "greet",
            "examples": [
                {"text": "Hi"}, {"text": "Hello"}, {"text": "Hey there"}, {"text": "Good morning"},
                {"text": "Good evening"}, {"text": "How are you?"}, {"text": "What's up?"},
                {"text": "How's it going?"}
            ]
        },
        {
            "intent": "goodbye",
            "examples": [
                {"text": "Goodbye"}, {"text": "See you later"}, {"text": "Bye"}, {"text": "Catch you later"},
                {"text": "Take care"}, {"text": "Have a good day"}, {"text": "See you soon"}
            ]
        },
        {
            "intent": "vehicle_info",
            "examples": [
                {"text": "Tell me about the Toyota Corolla"}, {"text": "What is a Suzuki Wagon R 2016?"},
                {"text": "What do you know about the Suzuki Swift 2004?"},
                {"text": "Can you explain the Toyota Corolla?"},
                {"text": "What is the Toyota Corolla like?"}, {"text": "What’s special about Suzuki Swift 2004?"}
            ]
        },
        {
            "intent": "vehicle_parts",
            "examples": [
                {"text": "What are suspension springs?"},
                {"text": "Tell me about suspension springs for Toyota Corolla"},
                {"text": "How does a suspension spring work?"}, {"text": "What are coil springs in a Suzuki Swift?"},
                {"text": "What modifications can I make to my car's wheel offset?"},
                {"text": "How can I modify the front bumper on my Toyota Corolla?"},
                {"text": "Tell me about the shock absorbers for Suzuki Wagon R."},
                {"text": "What is the difference between suspension springs and coil springs?"},
                {"text": "What does a front bumper do?"}
            ]
        },
        {
            "intent": "modifications",
            "examples": [
                {"text": "What are wheel cover modifications?"}, {"text": "Can I modify the front bumper of my car?"},
                {"text": "Tell me about spoiler and wing modifications"},
                {"text": "How to change the wheel offset on my Toyota Corolla?"},
                {"text": "What modifications can I make to the suspension of a Suzuki Wagon R?"},
                {"text": "What are the benefits of a lowered suspension?"},
                {"text": "How can I improve the handling of my Suzuki Swift?"},
                {"text": "Can I install a bigger front bumper on my Toyota Corolla?"}
            ]
        },
        {
            "intent": "price_query",
            "examples": [
                {"text": "How much is a suspension spring for a Toyota Corolla?"},
                {"text": "What is the cost of modifying the wheel offset?"},
                {"text": "How much does it cost to change the bumper on a Suzuki Swift?"},
                {"text": "How much is a coil spring for a Suzuki Wagon R?"},
                {"text": "What’s the price for front bumper modification on a Toyota Corolla?"}
            ]
        },
        {
            "intent": "location_query",
            "examples": [
                {"text": "Where can I buy suspension springs?"},
                {"text": "Where can I get modifications for my Toyota Corolla?"},
                {"text": "Where to purchase a new front bumper for Suzuki Wagon R?"},
                {"text": "Where can I find a good place to buy coil springs?"},
                {"text": "Where can I get the best deals for wheel offset modifications?"}
            ]
        },
        {
            "intent": "car_maintenance",
            "examples": [
                {"text": "How often should I change suspension springs?"},
                {"text": "When should I replace the suspension springs of a Suzuki Swift?"},
                {"text": "What maintenance does the front bumper need?"},
                {"text": "How long do suspension springs last?"},
                {"text": "When should I get my car’s shock absorbers checked?"},
                {"text": "How often do I need to inspect the wheel offset?"}
            ]
        },
        {
            "intent": "wheel_offset_modifications",
            "examples": [
                {"text": "What is wheel offset?"}, {"text": "How can I adjust the wheel offset on my Toyota Corolla?"},
                {"text": "Tell me more about wheel offset modifications"},
                {"text": "How to modify the wheel offset of a Suzuki Wagon R?"},
                {"text": "What’s the importance of proper wheel offset?"},
                {"text": "How does wheel offset affect performance?"}
            ]
        },
        {
            "intent": "vehicle_comparison",
            "examples": [
                {"text": "How does the Toyota Corolla compare to the Suzuki Swift?"},
                {"text": "What’s better: Suzuki Wagon R or Toyota Corolla?"},
                {"text": "Which car is better for city driving: Toyota Corolla or Suzuki Swift 2004?"},
                {"text": "How do Toyota Corolla and Suzuki Swift compare in terms of suspension?"}
            ]
        },
        {
            "intent": "suspension_types",
            "examples": [
                {"text": "What types of suspension springs are there?"},
                {"text": "What’s the difference between coil springs and leaf springs?"},
                {"text": "How do coil springs work on a Toyota Corolla?"},
                {"text": "Are suspension springs different for front and rear?"}
            ]
        },
        {
            "intent": "help",
            "examples": [
                {"text": "Can you help me with vehicle parts?"}, {"text": "I need assistance with car modifications."},
                {"text": "Can you guide me on suspension spring installation?"},
                {"text": "What do I need for wheel offset changes?"}
            ]
        }
    ],
    "domain": {
        "version": "3.1",  # Added version key
        "intents": [
            "greet", "goodbye", "vehicle_info", "vehicle_parts", "modifications", "price_query", "location_query",
            "car_maintenance",
            "wheel_offset_modifications", "vehicle_comparison", "suspension_types", "help"
        ],
        "entities": [
            "vehicle", "part"
        ],
        "responses": {
            "utter_greet": [{"text": "Hello! How can I assist you today?"}],
            "utter_goodbye": [{"text": "Goodbye! Have a great day."}],
            "utter_vehicle_info": [{
                                       "text": "The Toyota Corolla is known for its reliability and fuel efficiency. It’s a compact car with excellent performance and resale value."}],
            "utter_vehicle_parts": [{
                                        "text": "Suspension springs are used to absorb shocks and provide a smoother ride. They are essential components of the suspension system."}],
            "utter_modifications": [{
                                        "text": "Modifications can include changing wheel offsets, replacing suspension springs, installing spoilers, or modifying front bumpers."}],
            "utter_price_query": [{
                                      "text": "The price of a suspension spring for a Toyota Corolla typically ranges from $100 to $150, depending on the brand."}],
            "utter_location_query": [{
                                         "text": "You can purchase suspension springs and other modifications at local auto parts stores or online retailers like Amazon and AutoZone."}],
            "utter_car_maintenance": [{
                                          "text": "It’s recommended to inspect your suspension springs every 30,000 miles and replace them every 50,000 miles."}],
            "utter_wheel_offset_modifications": [{
                                                     "text": "Wheel offset refers to the distance between the wheel’s mounting surface and the centerline of the wheel. Adjusting it can affect your vehicle's handling and appearance."}],
            "utter_vehicle_comparison": [{
                                             "text": "The Toyota Corolla is known for its reliability and better fuel efficiency, while the Suzuki Swift 2004 offers a more affordable option with a compact size suitable for city driving."}],
            "utter_suspension_types": [{
                                           "text": "There are two main types of suspension springs: coil springs and leaf springs. Coil springs are more common in modern vehicles and provide better ride quality."}],
            "utter_help": [{
                               "text": "I can assist you with information about vehicle parts, modifications, pricing, or maintenance. How can I help you today?"}]
        }
    },
    "stories": [
        {
            "story": "greet and vehicle query",
            "steps": [
                {"intent": "greet"},
                {"action": "utter_greet"},
                {"intent": "vehicle_info"},
                {"action": "utter_vehicle_info"}
            ]
        },
        {
            "story": "goodbye conversation",
            "steps": [
                {"intent": "greet"},
                {"action": "utter_greet"},
                {"intent": "goodbye"},
                {"action": "utter_goodbye"}
            ]
        },
        {
            "story": "vehicle part inquiry",
            "steps": [
                {"intent": "vehicle_parts"},
                {"action": "utter_vehicle_parts"}
            ]
        },
        {
            "story": "modification query",
            "steps": [
                {"intent": "modifications"},
                {"action": "utter_modifications"}
            ]
        },
        {
            "story": "price query",
            "steps": [
                {"intent": "price_query"},
                {"action": "utter_price_query"}
            ]
        },
        {
            "story": "location query",
            "steps": [
                {"intent": "location_query"},
                {"action": "utter_location_query"}
            ]
        },
        {
            "story": "car maintenance query",
            "steps": [
                {"intent": "car_maintenance"},
                {"action": "utter_car_maintenance"}
            ]
        },
        {
            "story": "wheel offset modification query",
            "steps": [
                {"intent": "wheel_offset_modifications"},
                {"action": "utter_wheel_offset_modifications"}
            ]
        },
        {
            "story": "vehicle comparison",
            "steps": [
                {"intent": "vehicle_comparison"},
                {"action": "utter_vehicle_comparison"}
            ]
        },
        {
            "story": "suspension types",
            "steps": [
                {"intent": "suspension_types"},
                {"action": "utter_suspension_types"}
            ]
        },
        {
            "story": "help query",
            "steps": [
                {"intent": "help"},
                {"action": "utter_help"}
            ]
        }
    ]
}

# Write the nlu data to nlu.yml
with open("nlu.yml", "w") as nlu_file:
    yaml.dump({"nlu": data["nlu"]}, nlu_file, default_flow_style=False)

# Write the domain data to domain.yml
with open("domain.yml", "w") as domain_file:
    yaml.dump(data["domain"], domain_file, default_flow_style=False)

# Write the stories data to stories.yml
with open("stories.yml", "w") as stories_file:
    yaml.dump({"stories": data["stories"]}, stories_file, default_flow_style=False)

print("Rasa training files have been generated successfully!")
