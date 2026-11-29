from flask import Flask, render_template, request, redirect
import database_connector as db

app = Flask(__name__)

db.create_db_table()

@app.route('/')
def index():
    tracks = db.get_all_items()
    return render_template('index.html', tracks=tracks)

# Create
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        artist = request.form['artist']
        album = request.form['album']
        year = request.form['year']
        db.insert_item(title, artist, album, year)
        return redirect('/')
    return render_template('add.html')

# Update
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        title = request.form['title']
        artist = request.form['artist']
        album = request.form['album']
        year = request.form['year']
        db.update_item(id, title, artist, album, year)
        return redirect('/')
    track = db.get_item_by_id(id)
    return render_template('edit.html', track=track)

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    db.delete_item(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
