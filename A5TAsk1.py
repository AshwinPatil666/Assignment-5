my_dic={"Alice":85,"Sam":80,"Rock":95}
a=input("Enter the student's name: ")
if a in my_dic:
    print(a,"'s marks: ",my_dic[a]) 
else:
    print("Student is not found")       