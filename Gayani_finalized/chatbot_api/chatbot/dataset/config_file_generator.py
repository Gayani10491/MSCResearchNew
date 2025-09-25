import yaml

# Define the content of the config.yml file
config_data = {
    "version": "3.1",  # Add version key to avoid warnings
    "language": "en",
    "pipeline": [
        {"name": "SpacyNLP", "model": "en_core_web_sm"},
        {"name": "SpacyTokenizer"},
        {"name": "SpacyEntityExtractor"},
        {"name": "RegexEntityExtractor"},
        {"name": "CRFEntityExtractor"},
        {"name": "EntitySynonymMapper"},
        {"name": "CountVectorsFeaturizer"},
        {"name": "TFIDFVectorizer"},
        {"name": "CountVectorsFeaturizer"},
        {"name": "DIETClassifier", "epochs": 100},
        {"name": "EntitySynonymMapper"},
        {"name": "ResponseSelector", "epochs": 100},
        {"name": "FallbackClassifier", "threshold": 0.3},
        {"name": "SklearnIntentClassifier"}
    ],
    "policies": [
        {"name": "RulePolicy"},
        {"name": "MemoizationPolicy"},
        {"name": "TEDPolicy", "max_history": 5, "epochs": 100}
    ]
}

# Write the config_data to a config.yml file
with open("config.yml", "w") as config_file:
    yaml.dump(config_data, config_file, default_flow_style=False)

print("config.yml file has been created successfully!")
