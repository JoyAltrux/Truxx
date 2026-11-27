import yaml 
import json 
import os 

config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yml')
with open (config_path,'r',encoding ='utf-8')as config_file :
    config =yaml .safe_load (config_file )


valid_language_codes =[]
lang_directory = os.path.join(os.path.dirname(os.path.dirname(__file__)), "lang")

current_language_code =config ['LANGUAGE']

for filename in os .listdir (lang_directory ):
    if filename .startswith ("lang.")and filename .endswith (".json")and os .path .isfile (
    os .path .join (lang_directory ,filename )):
        language_code =filename .split (".")[1 ]
        valid_language_codes .append (language_code )

def load_current_language ()->dict :
    lang_file_path =os .path .join (
    lang_directory ,f"lang.{current_language_code}.json")
    with open (lang_file_path ,encoding ="utf-8")as lang_file :
        current_language =json .load (lang_file )
    return current_language 


def load_instructions ()->dict :
    instructions ={}
    instructions_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "instructions")
    for file_name in os .listdir (instructions_dir):
        if file_name .endswith ('.txt'):
            file_path =os .path .join (instructions_dir,file_name )
            with open (file_path ,'r',encoding ='utf-8')as file :
                file_content =file .read ()

                variable_name =file_name .split ('.')[0 ]
                instructions [variable_name ]=file_content 
    return instructions 

def load_active_channels ()->dict :
    channels_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "channels.json")
    if os .path .exists (channels_path):
        with open (channels_path,"r",encoding ='utf-8')as f :
            active_channels =json .load (f )
    return active_channels 
"""
: ! zvtxr4tnx._ !
    + Discord: zvtxr4tnx._
    + Community: https://dsc.gg/zvtxr4tnx._ (Truxx)
    + for any queries reach out Community or DM me.
"""
