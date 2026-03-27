
student_data={
 
 
 
 
 
    "id1":{"name":"sara","class":"V","subject":"english,maths"},
    "id2":{"name":"david","class":"V","subject":"english,maths"},
    "id3":{"name":"sara","class":"V","subject":"english,maths"},
    "id4":{"name":"alex","class":"V","subject":"english,maths"},
}


result ={}
seen_keys=[]

for student_id,details in student_data.items():
    unique_data=(details["name"], details["class"], details["subject"])

    if unique_data not in seen_keys:
        seen_keys.append(unique_data)
        result[student_id]=details

for k,v in result.items():
    print(k,":",v)