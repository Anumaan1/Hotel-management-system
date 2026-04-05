from flask import Flask, render_template, request, redirect, session, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    return sqlite3.connect("database.db")

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user = request.form['username'].lower()
    pwd = request.form['password']

    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (user, pwd))
    data = cur.fetchone()

    if data:
        session['user'] = user
        return redirect('/dashboard')
    else:
        flash("Invalid login")
        return redirect('/')

@app.route('/signup', methods=['POST'])
def signup():
    user = request.form['username'].lower()
    pwd = request.form['password']

    db = get_db()
    cur = db.cursor()

    try:
        cur.execute("INSERT INTO users(username,password) VALUES(?,?)", (user, pwd))
        db.commit()
        flash("Signup successful")
    except:
        flash("User already exists")

    return redirect('/')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')

    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM rooms")
    rooms = cur.fetchall()

    return render_template('dashboard.html', rooms=rooms, user=session['user'])

@app.route('/book', methods=['POST'])
def book():
    if 'user' not in session:
        return redirect('/')

    room_id = request.form['room_id']
    check_in = request.form['check_in']
    check_out = request.form['check_out']
    user = session['user']

    db = get_db()
    cur = db.cursor()

    cur.execute("SELECT * FROM bookings WHERE room_id=?", (room_id,))
    if cur.fetchone():
        flash("Room already booked")
        return redirect('/dashboard')

    cur.execute("INSERT INTO bookings(username,room_id,check_in,check_out) VALUES(?,?,?,?)",
                (user, room_id, check_in, check_out))

    cur.execute("UPDATE rooms SET status='Booked' WHERE room_id=?", (room_id,))
    db.commit()

    flash("Room booked successfully!")
    return redirect('/dashboard')

@app.route('/mybookings')
def mybookings():
    if 'user' not in session:
        return redirect('/')

    user = session['user']
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM bookings WHERE username=? ORDER BY id DESC", (user,))
    data = cur.fetchall()

    return render_template('mybookings.html', bookings=data, user=user)

@app.route('/cancel/<int:id>')
def cancel(id):
    if 'user' not in session:
        return redirect('/')

    db = get_db()
    cur = db.cursor()

    cur.execute("SELECT room_id FROM bookings WHERE id=?", (id,))
    room = cur.fetchone()

    if room:
        room_id = room[0]
        cur.execute("DELETE FROM bookings WHERE id=?", (id,))
        cur.execute("UPDATE rooms SET status='Available' WHERE room_id=?", (room_id,))
        db.commit()

    flash("Booking cancelled")
    return redirect('/mybookings')

@app.route('/bill/<int:id>')
def bill(id):
    if 'user' not in session:
        return redirect('/')

    db = get_db()
    cur = db.cursor()

    cur.execute("""
        SELECT bookings.id, bookings.room_id, rooms.type, rooms.price, bookings.check_in, bookings.check_out
        FROM bookings
        JOIN rooms ON bookings.room_id = rooms.room_id
        WHERE bookings.id=?
    """, (id,))

    data = cur.fetchone()
    return render_template('bill.html', data=data, user=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
