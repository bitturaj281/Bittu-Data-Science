from flask import *
from db import get_connection,init_db,DB_NAME
app=Flask(__name__)
init_db()
@app.route("/",methods=['GET','POST'])
def stu_reg():
    if request.method=="POST":
        full_name=request.form.get('full-name')
        email=request.form.get('email')
        password=request.form.get('password')
        mob=request.form.get('mobile')
        gender=request.form.get('gender')
        aadhaar=request.form.get('aadhaar')
        conn=get_connection(DB_NAME)
        try:
            with conn.cursor() as cursor:
                    query='''INSERT INTO STUDENTS (SFULL_NAME,SEMAIL,SPASS,MOB,GENDER,AADHAAR) VALUES(%s,%s,%s,%s,%s,%s)'''
                    values=(full_name,email,password,mob,gender,aadhaar)
                    cursor.execute(query,values)
                    conn.commit()
                    return redirect(url_for('get_all_stu'))
                    # return "Data added succesful"
        except Exception as e:
             print("Error :",e)
        finally:
             conn.close()
        return render_template("stu_reg.html")
    
    else:
        
        return render_template("stu_reg.html")
    

@app.route("/get-stu")
def get_all_stu():
    user=[]
    conn=get_connection(DB_NAME)
    try:
        with conn.cursor() as cursor:
                query='''SELECT * FROM STUDENTS'''
                cursor.execute(query)
                for i in cursor.fetchall():
                      user.append(i)
                
    except Exception as e:
             print("Error :",e)
    finally:
            conn.close()
    return render_template("all_stu.html",users=user)


# Delete data

@app.route('/delete/<int:id>')
def delete_stu(id):
    print(id)
    try:
        conn=get_connection(DB_NAME)
        cur=conn.cursor()
        query=f"DELETE FROM STUDENTS WHERE SID={id}"
        cur.execute(query)
        conn.commit()
        return redirect(url_for('get_all_stu'))
    except Exception as e:
         print(e)
    return f"Data not deleted"

@app.route("/edit/<int:id>",methods=['GET','POST'])
def edit_user(id):
    if request.method=="POST":
          conn=get_connection(DB_NAME)
          full_name=request.form.get('full-name')
          email=request.form.get('email')
          password=request.form.get('password')
          mob=request.form.get('mobile')
          gender=request.form.get('gender')
          aadhaar=request.form.get('aadhaar')
          print(full_name,email,password,mob,gender,aadhaar)
          try:
                with conn.cursor() as cursor:
                      query="UPDATE STUDENTS SET SFULL_NAME=%s,SEMAIL=%s ,SPASS=%s, MOB=%s, GENDER=%s, AADHAAR=%s WHERE SID=%s"
                      values=(full_name,email,password,mob,gender,aadhaar,id)
                      cursor.execute(query,values)
                      conn.commit()
                      return redirect(url_for('get_all_stu'))
          except Exception as e:
                print(e)
          return f"Data Not updated.. {e}"
    else:
        user=[]
        conn=get_connection(DB_NAME)
        try:
            with conn.cursor() as cursor:
                    query=f'''SELECT * FROM STUDENTS WHERE SID={id}'''
                    cursor.execute(query)
                    for i in cursor.fetchall():
                        user.append(i)
                    print(user)
                    
        except Exception as e:
                print("Error :",e)
        finally:
                conn.close()
        return render_template("edit_stu.html",users=user)
      

# Searching 
@app.route("/search")
def search_data():
    query=request.args.get('query')
    user=[]
    conn=get_connection(DB_NAME)
    if query:
        try:
            with conn.cursor() as cursor:
                    query=F'''SELECT * FROM STUDENTS WHERE SID={query}'''
                    cursor.execute(query)
                    for i in cursor.fetchall():
                        user.append(i)
                    
        except Exception as e:
                print("Error :",e)
        finally:
                conn.close()
        
        return render_template("all_stu.html",users=user)
    else:
          user=[]
    conn=get_connection(DB_NAME)
    try:
        with conn.cursor() as cursor:
                query='''SELECT * FROM STUDENTS'''
                cursor.execute(query)
                for i in cursor.fetchall():
                      user.append(i)
                
    except Exception as e:
             print("Error :",e)
    finally:
            conn.close()
    return render_template("all_stu.html",users=user)

@app.route("/add-column")
def add_column():
    try:
        with open("update.txt",'r') as fe:
              query=fe.read().strip()
        conn = get_connection(DB_NAME)
        with conn.cursor() as cursor:
            cursor.execute(query)
            conn.commit()
            conn.close()
        return "Column added successfully!"
    except Exception as e:
        print("Error:",e)         

@app.route("/dashboard") 
def dashboard():
    male_count = 0
    female_count = 0
    total_student=0
    total_adhar=0

    conn = get_connection(DB_NAME)
    cur = conn.cursor()
    query = "SELECT * FROM STUDENTS"
    cur.execute(query)

    for row in cur.fetchall():
        total_student+=1

        if row['GENDER'].lower() == "male":
            male_count += 1
        elif row['GENDER'].lower() == "female":
            female_count += 1

    cur.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_student=total_student,
        male_count=male_count,
        female_count=female_count,
        total_adhar=total_adhar
    )


app.run(debug=True)