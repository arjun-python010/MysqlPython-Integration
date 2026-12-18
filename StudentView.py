from mysql import connector

class StudentManagement():
    def __init__(self):
        self.connection = connector.connect(
            host="localhost",
            user="root",
            database="students_db",
            password="Arjun@2004"
        )
        print("Connection Successfull...")
    def put(self,**kwargs):
        try:
            self.cursor=self.connection.cursor()
            query="INSERT INTO student (name,course,mark) values (%s,%s,%s)"
            values=(
                kwargs["name"],
                kwargs["course"],
                kwargs["mark"]
            )
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data Added Successfully...")
        except Exception as e:
            print(e)
    def get(self):
        try:
            self.cursor=self.connection.cursor()
            query="SELECT * FROM student"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            if records:
                for i in records:
                    print(i)
            else:
                print("No Data Found!!!")
        except Exception as e:
            print(e)        
    def get_object(self,student_id=None):
        try:
            self.cursor=self.connection.cursor()
            query="SELECT * FROM student WHERE student_id=%s"
            values=(student_id,)
            self.cursor.execute(query,values)
            records=self.cursor.fetchone()
            return records
        except Exception as e:
            print(e)
    def retrieve(self,student_id=None):
        try:
            records=self.get_object(student_id=student_id)
            if records:
                print(records)
            else:
                print("No Matching Data For The Id!!!")
        except Exception as e:
            print(e)        
    def delete(self,student_id=None):
        try:
            records=self.get_object(student_id=student_id)
            self.cursor=self.connection.cursor()
            query="DELETE FROM student WHERE student_id=%s"
            values=(student_id,)
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data Deleted Successfully...")
        except Exception as e:
            print(e)
    def post(self,student_id=None,**kwargs):
        try:
            records=self.get_object(student_id=student_id)
            if records!=None:
                self.cursor=self.connection.cursor()
                placeholder=""
                for k in kwargs.keys():
                    placeholder += k+"=%s, "
                placeholder=placeholder.rstrip(", ")
                query=f"UPDATE student set {placeholder} where student_id=%s"
                values=[v for v in kwargs.values()]
                values.append(student_id)
                self.cursor.execute(query,values)
                self.connection.commit()
                print("Data Update Successfully...")
            else:
                print("No data Found!!!")
        except Exception as e:
            print(e)
    def close_connection(self):
        try:
            if self.connection.is_connected():
                self.connection.close()
                print("connection Closed....")
        except Exception as e:
            print(e)
            
                                                                                      
s=StudentManagement() 
# s.close_connection()                                  

# s.put(name="Neeraj",course="Bcom",mark=92) 
# s.get()
# s.retrieve(student_id=2)
# s.delete(student_id=3) 
# s.post(student_id=1,name="Arjun S",course="BCA",mark=93)

 

try:
    while True:
        print("-----Student Management-----")
        print("1.Insert a record")
        print("2.Get all data")
        print("3.Get a particular data using id")
        print("4.Delete a record using id")
        print("5.Update a record using id")
        print("6.Exit")
    

        choice=input("Enter Your Choice : ")
        if choice=="1":
            name = input("Enter Student Name: ")
            course = input("Enter Course: ")
            mark = float(input("Enter Mark: "))
            s.put(name=name,course=course,mark=mark)
        elif choice=="2":
            s.get()
        elif choice=="3":
            student_id = int(input("Enter Student ID: "))
            s.retrieve(student_id=student_id)
        elif choice=="4":
            student_id=int(input("Enter Student ID : "))
            s.delete(student_id=student_id)
        elif choice=="5":
            student_id = int(input("Enter Student ID: "))
            name = input("Enter New Name: ")
            course = input("Enter New Course: ")
            mark = float(input("Enter New Mark: "))
            s.post(student_id=student_id,name=name,course=course,mark=mark)
        elif choice=="6":
            break  
except ValueError:
    print("Invalid input!!!")
finally:
    s.close_connection()                