mport json

def lambda_handler(event, context):

        print("Event received:", event)

            method = event.get('httpMethod', None)
                body = {}

                    if event.get('body'):
                                try:
                                                body = json.loads(event['body'])
                                                        except Exception as e:
                                                                        print("Body parsing error:", str(e))

                                                                            return {
                                                                                            "statusCode": 200,
                                                                                                    "body": json.dumps({
                                                                                                                    "method": method,
                                                                                                                                "body": body,
                                                                                                                                            "message": "Function executed successfully"
                                                                                                                                                    })
                                                                                                        }
