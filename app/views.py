from django.shortcuts import render
import json
# Create your views here.
# p_data={
#     "name":"sumit",
#     "age":"19",
#     "city":"bhopal",
    
# }

# j_data=json.dumps(p_data)
# print(j_data)
# print(type(j_data))

j_data='{"active1":true,"active2":false,"active3":null}'

# j_data=json.dumps(p_data)
# print(j_data)
# print(type(j_data))

p_data=json.loads(j_data)
print(p_data)
print(type(p_data))
