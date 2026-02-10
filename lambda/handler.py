# Lambda function that accepts a POST request with `user_question` and `user_pax_id`
import json

def lambda_handler(event, context):
    # Ensure the request is a POST request
    if event['httpMethod'] != 'POST':
        return {
            'statusCode': 405,
            'body': json.dumps({'error': 'Method Not Allowed'})
        }
    
    # Parse the body of the request
    try:
        body = json.loads(event['body'])
        user_question = body.get('user_question')
        user_pax_id = body.get('user_pax_id')
        
        if not user_question or not user_pax_id:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Missing user_question or user_pax_id'})
            }
        
        # Process the data (example response)
        response_message = f"Received question: '{user_question}' from user: {user_pax_id}"
        
        return {
            'statusCode': 200,
            'body': json.dumps({'message': response_message})
        }
    
    except json.JSONDecodeError:
        return {
            'statusCode': 400,
            'body': json.dumps({'error': 'Invalid JSON in request body'})
        }
