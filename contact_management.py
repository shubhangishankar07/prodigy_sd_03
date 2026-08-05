contacts={}
while True:
 print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
 c=input("Choice: ")
 if c=="1":
  n=input("Name: ");p=input("Phone: ");e=input("Email: ");contacts[n]={"Phone":p,"Email":e};print("Added")
 elif c=="2":
  [print(k,v) for k,v in contacts.items()] or None
 elif c=="3":
  n=input("Name: ");print(contacts.get(n,"Not Found"))
 elif c=="4":
  n=input("Name: ");contacts.pop(n,None);print("Done")
 elif c=="5": break
