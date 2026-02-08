import requests  # Import the requests library to handle HTTP requests
import json

def emotion_detector(text_to_analyze):  # function for emotion detetction
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'  # URL of the NLP
    myobj = { "raw_document": { "text": text_to_analyze } }  # Create a dictionary with the text to be analyzed
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = myobj, headers=header)  # Send a POST request to the API with the text and headers
    #return response.text  # Return the response text from the API
    # Parsing the JSON response from the API
    #return response.text  # Return the response text from the API
    # Parsing the JSON response from the API
    formatted_response = json.loads(response.text)

    #return formatted_response
    
    

    #Dict to get the dominant emotion
    if response.status_code == 200:
        #emotion detection label and score from the response
        anger_score = formatted_response['emotionPredictions'][0]['emotion']['anger']
        disgust_score = formatted_response['emotionPredictions'][0]['emotion']['disgust']
        fear_score = formatted_response['emotionPredictions'][0]['emotion']['fear']
        joy_score = formatted_response['emotionPredictions'][0]['emotion']['joy']
        sadness_score = formatted_response['emotionPredictions'][0]['emotion']['sadness']
        emotions_score = {'anger': anger_score, 'disgust': disgust_score, 'fear': fear_score, 'joy': joy_score, 'sadness': sadness_score}
        #dominant emotion
        dominant_emotion_max = max(emotions_score, key = emotions_score.get)
    elif response.status_code == 500:
        #emotion detection label and score from the response
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        emotions_score  = None
        dominant_emotion_max = None
    elif response.status_code == 400:
        anger_score = None
        disgust_score = None
        fear_score = None
        joy_score = None
        sadness_score = None
        emotions_score  = None
        dominant_emotion_max = None
        


    # Returning a dictionary containing emtoion detection results
    return {'anger': anger_score, 'disgust': disgust_score, 'fear': fear_score, 'joy': joy_score, 'sadness': sadness_score, 'dominant_emotion': dominant_emotion_max}
