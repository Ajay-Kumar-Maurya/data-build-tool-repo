from dotenv import load_dotenv
import os

# This custom script to load environment variables.
load_dotenv() # Loads vars into os.environ
os.system("dbt run-operation my_env_macro") # This subprocess inherits those vars