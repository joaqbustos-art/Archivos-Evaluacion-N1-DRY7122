import json

with open('myfile.json') as json_file:
    ourjson = json.load(json_file)

print("Token:", ourjson["access_token"])
print("Expira en:", ourjson["expires_in"])
