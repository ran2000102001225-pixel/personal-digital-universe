from flask import Flask, render_template, jsonify, request
from data_manager import data_manager
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# 初始化数据库
def init_db():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS notes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT NOT NULL,
                  content TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

# 确保数据库初始化
init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/podcast')
def podcast():
    podcasts = data_manager.get_data('podcast')
    return render_template('podcast.html', podcasts=podcasts)

@app.route('/movie')
def movie():
    movies = data_manager.get_data('movie')
    return render_template('movie.html', movies=movies)

@app.route('/game')
def game():
    game_data = data_manager.get_data('game')
    return render_template('game.html', game_data=game_data)

@app.route('/travel')
def travel():
    travel_data = data_manager.get_data('travel')
    return render_template('travel.html', travel_data=travel_data)

@app.route('/feminism')
def feminism():
    feminism_data = data_manager.get_data('feminism')
    return render_template('feminism.html', feminism_data=feminism_data)

@app.route('/programming')
def programming():
    programming_data = data_manager.get_data('programming')
    blog = data_manager.get_data('blog')
    return render_template('programming.html', programming=programming_data, blog=blog)

@app.route('/freelance')
def freelance():
    freelance_data = data_manager.get_data('freelance')
    return render_template('freelance.html', freelance_data=freelance_data)

@app.route('/cooking')
def cooking():
    cooking_data = data_manager.get_data('cooking')
    return render_template('cooking.html', cooking_data=cooking_data)

@app.route('/writing')
def writing():
    writing_data = data_manager.get_data('writing')
    return render_template('writing.html', writing=writing_data)

@app.route('/script_kill')
def script_kill():
    script_data = data_manager.get_data('script_kill')
    return render_template('script_kill.html', script_kill=script_data)

@app.route('/variety')
def variety():
    variety_data = data_manager.get_data('variety')
    return render_template('variety.html', variety=variety_data)

@app.route('/werewolf')
def werewolf():
    werewolf_data = data_manager.get_data('werewolf')
    return render_template('werewolf.html', werewolf=werewolf_data)

@app.route('/finance')
def finance():
    finance_data = data_manager.get_data('finance')
    return render_template('finance.html', finance=finance_data)

@app.route('/language')
def language():
    language_data = data_manager.get_data('language')
    return render_template('language.html', language=language_data)

@app.route('/notes')
def notes():
    return render_template('notes.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/api/<category>')
def get_api(category):
    data = data_manager.get_data(category)
    return jsonify({'success': True, 'data': data})

@app.route('/api/<category>', methods=['POST'])
def add_api(category):
    item = request.json
    if item:
        result = data_manager.add_item(category, item)
        if result:
            return jsonify({'success': True, 'data': result})
    return jsonify({'success': False, 'error': 'Failed to add item'})

@app.route('/api/<category>/<int:item_id>', methods=['DELETE'])
def delete_api(category, item_id):
    if data_manager.delete_item(category, item_id):
        return jsonify({'success': True})
    return jsonify({'success': False, 'error': 'Failed to delete item'})

@app.route('/api/<category>', methods=['PUT'])
def update_api(category):
    data = request.json
    if data:
        data_manager.update_data(category, data)
        return jsonify({'success': True})
    return jsonify({'success': False, 'error': 'Failed to update data'})

@app.route('/api/wallpapers/random')
def get_random_wallpaper():
    wallpapers = [
        # 动漫风格壁纸
        {
            "id": 1,
            "name": "动漫少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20with%20long%20pink%20hair%20in%20a%20beautiful%20garden%20with%20cherry%20blossoms%20soft%20pastel%20colors%20anime%20style&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20pink%20hair%20cherry%20blossom&image_size=square",
            "colors": ["#FFB6C1", "#FFC0CB", "#FFF0F5"],
            "type": "anime"
        },
        {
            "id": 2,
            "name": "星空少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20looking%20at%20starry%20night%20sky%20with%20galaxy%20background%20purple%20and%20blue%20colors%20dreamy%20anime%20art&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20starry%20sky%20galaxy&image_size=square",
            "colors": ["#9370DB", "#4169E1", "#00CED1"],
            "type": "anime"
        },
        {
            "id": 3,
            "name": "海边动漫",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20style%20beautiful%20seaside%20sunset%20with%20anime%20girl%20walking%20on%20beach%20romantic%20atmosphere&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20beach%20sunset%20girl&image_size=square",
            "colors": ["#FFA07A", "#FFB6C1", "#87CEEB"],
            "type": "anime"
        },
        {
            "id": 4,
            "name": "魔法少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=magical%20girl%20anime%20character%20with%20sparkling%20magic%20effects%20fantasy%20style%20colorful&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=magical%20girl%20anime%20magic&image_size=square",
            "colors": ["#FF69B4", "#9370DB", "#00CED1"],
            "type": "anime"
        },
        {
            "id": 5,
            "name": "校园动漫",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20school%20girl%20in%20Japanese%20school%20uniform%20cherry%20blossom%20spring%20season%20soft%20colors&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20school%20girl%20cherry%20blossom&image_size=square",
            "colors": ["#FFB6C1", "#FFDAB9", "#87CEEB"],
            "type": "anime"
        },
        {
            "id": 6,
            "name": "森林精灵",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20forest%20spirit%20girl%20with%20green%20hair%20surrounded%20by%20magic%20forest%20fantasy%20anime&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20forest%20spirit%20girl&image_size=square",
            "colors": ["#98FB98", "#32CD32", "#228B22"],
            "type": "anime"
        },
        # 纯色壁纸
        {
            "id": 7,
            "name": "纯净紫色",
            "url": "https://placehold.co/1920x1080/9370DB/FFFFFF?text=Pure+Purple",
            "thumbnail": "https://placehold.co/400x300/9370DB/FFFFFF?text=Purple",
            "colors": ["#9370DB"],
            "type": "solid"
        },
        {
            "id": 8,
            "name": "樱花粉色",
            "url": "https://placehold.co/1920x1080/FFB6C1/FFFFFF?text=Sakura+Pink",
            "thumbnail": "https://placehold.co/400x300/FFB6C1/FFFFFF?text=Pink",
            "colors": ["#FFB6C1"],
            "type": "solid"
        },
        {
            "id": 9,
            "name": "天空蓝色",
            "url": "https://placehold.co/1920x1080/87CEEB/FFFFFF?text=Sky+Blue",
            "thumbnail": "https://placehold.co/400x300/87CEEB/FFFFFF?text=Blue",
            "colors": ["#87CEEB"],
            "type": "solid"
        },
        {
            "id": 10,
            "name": "薄荷绿色",
            "url": "https://placehold.co/1920x1080/98FB98/FFFFFF?text=Mint+Green",
            "thumbnail": "https://placehold.co/400x300/98FB98/FFFFFF?text=Mint",
            "colors": ["#98FB98"],
            "type": "solid"
        },
        {
            "id": 11,
            "name": "薰衣草紫",
            "url": "https://placehold.co/1920x1080/E6E6FA/333333?text=Lavender",
            "thumbnail": "https://placehold.co/400x300/E6E6FA/333333?text=Lavender",
            "colors": ["#E6E6FA"],
            "type": "solid"
        },
        {
            "id": 12,
            "name": "深夜深蓝",
            "url": "https://placehold.co/1920x1080/1a1a3e/FFFFFF?text=Midnight+Blue",
            "thumbnail": "https://placehold.co/400x300/1a1a3e/FFFFFF?text=Midnight",
            "colors": ["#1a1a3e"],
            "type": "solid"
        }
    ]
    import random
    return jsonify({'success': True, 'data': random.choice(wallpapers)})

@app.route('/api/wallpapers')
def get_wallpapers():
    wallpapers = [
        # 动漫风格壁纸
        {
            "id": 1,
            "name": "动漫少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20with%20long%20pink%20hair%20in%20a%20beautiful%20garden%20with%20cherry%20blossoms%20soft%20pastel%20colors%20anime%20style&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20pink%20hair%20cherry%20blossom&image_size=square",
            "colors": ["#FFB6C1", "#FFC0CB", "#FFF0F5"],
            "type": "anime"
        },
        {
            "id": 2,
            "name": "星空少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20looking%20at%20starry%20night%20sky%20with%20galaxy%20background%20purple%20and%20blue%20colors%20dreamy%20anime%20art&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20girl%20starry%20sky%20galaxy&image_size=square",
            "colors": ["#9370DB", "#4169E1", "#00CED1"],
            "type": "anime"
        },
        {
            "id": 3,
            "name": "海边动漫",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20style%20beautiful%20seaside%20sunset%20with%20anime%20girl%20walking%20on%20beach%20romantic%20atmosphere&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20beach%20sunset%20girl&image_size=square",
            "colors": ["#FFA07A", "#FFB6C1", "#87CEEB"],
            "type": "anime"
        },
        {
            "id": 4,
            "name": "魔法少女",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=magical%20girl%20anime%20character%20with%20sparkling%20magic%20effects%20fantasy%20style%20colorful&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=magical%20girl%20anime%20magic&image_size=square",
            "colors": ["#FF69B4", "#9370DB", "#00CED1"],
            "type": "anime"
        },
        {
            "id": 5,
            "name": "校园动漫",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20school%20girl%20in%20Japanese%20school%20uniform%20cherry%20blossom%20spring%20season%20soft%20colors&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20school%20girl%20cherry%20blossom&image_size=square",
            "colors": ["#FFB6C1", "#FFDAB9", "#87CEEB"],
            "type": "anime"
        },
        {
            "id": 6,
            "name": "森林精灵",
            "url": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20forest%20spirit%20girl%20with%20green%20hair%20surrounded%20by%20magic%20forest%20fantasy%20anime&image_size=landscape_16_9",
            "thumbnail": "https://neeko-copilot.bytedance.net/api/text_to_image?prompt=anime%20forest%20spirit%20girl&image_size=square",
            "colors": ["#98FB98", "#32CD32", "#228B22"],
            "type": "anime"
        },
        # 纯色壁纸
        {
            "id": 7,
            "name": "纯净紫色",
            "url": "https://placehold.co/1920x1080/9370DB/FFFFFF?text=Pure+Purple",
            "thumbnail": "https://placehold.co/400x300/9370DB/FFFFFF?text=Purple",
            "colors": ["#9370DB"],
            "type": "solid"
        },
        {
            "id": 8,
            "name": "樱花粉色",
            "url": "https://placehold.co/1920x1080/FFB6C1/FFFFFF?text=Sakura+Pink",
            "thumbnail": "https://placehold.co/400x300/FFB6C1/FFFFFF?text=Pink",
            "colors": ["#FFB6C1"],
            "type": "solid"
        },
        {
            "id": 9,
            "name": "天空蓝色",
            "url": "https://placehold.co/1920x1080/87CEEB/FFFFFF?text=Sky+Blue",
            "thumbnail": "https://placehold.co/400x300/87CEEB/FFFFFF?text=Blue",
            "colors": ["#87CEEB"],
            "type": "solid"
        },
        {
            "id": 10,
            "name": "薄荷绿色",
            "url": "https://placehold.co/1920x1080/98FB98/FFFFFF?text=Mint+Green",
            "thumbnail": "https://placehold.co/400x300/98FB98/FFFFFF?text=Mint",
            "colors": ["#98FB98"],
            "type": "solid"
        },
        {
            "id": 11,
            "name": "薰衣草紫",
            "url": "https://placehold.co/1920x1080/E6E6FA/333333?text=Lavender",
            "thumbnail": "https://placehold.co/400x300/E6E6FA/333333?text=Lavender",
            "colors": ["#E6E6FA"],
            "type": "solid"
        },
        {
            "id": 12,
            "name": "深夜深蓝",
            "url": "https://placehold.co/1920x1080/1a1a3e/FFFFFF?text=Midnight+Blue",
            "thumbnail": "https://placehold.co/400x300/1a1a3e/FFFFFF?text=Midnight",
            "colors": ["#1a1a3e"],
            "type": "solid"
        }
    ]
    return jsonify({'success': True, 'data': wallpapers})

# 笔记API
@app.route('/api/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('SELECT * FROM notes ORDER BY created_at DESC')
    notes = []
    for row in c.fetchall():
        notes.append({
            'id': row[0],
            'title': row[1],
            'content': row[2],
            'created_at': row[3],
            'updated_at': row[4]
        })
    conn.close()
    return jsonify({'success': True, 'data': notes})

@app.route('/api/notes/<int:note_id>', methods=['GET'])
def get_note(note_id):
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('SELECT * FROM notes WHERE id = ?', (note_id,))
    row = c.fetchone()
    conn.close()
    if row:
        return jsonify({
            'success': True,
            'data': {
                'id': row[0],
                'title': row[1],
                'content': row[2],
                'created_at': row[3],
                'updated_at': row[4]
            }
        })
    return jsonify({'success': False, 'error': 'Note not found'})

@app.route('/api/notes', methods=['POST'])
def create_note():
    data = request.json
    if not data or 'title' not in data or 'content' not in data:
        return jsonify({'success': False, 'error': 'Missing title or content'})
    
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('INSERT INTO notes (title, content) VALUES (?, ?)',
              (data['title'], data['content']))
    conn.commit()
    note_id = c.lastrowid
    conn.close()
    return jsonify({'success': True, 'note_id': note_id})

@app.route('/api/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    data = request.json
    if not data:
        return jsonify({'success': False, 'error': 'Missing data'})
    
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    
    if 'title' in data and 'content' in data:
        c.execute('UPDATE notes SET title = ?, content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
                  (data['title'], data['content'], note_id))
    elif 'title' in data:
        c.execute('UPDATE notes SET title = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
                  (data['title'], note_id))
    elif 'content' in data:
        c.execute('UPDATE notes SET content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
                  (data['content'], note_id))
    
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    conn = sqlite3.connect('notes.db')
    c = conn.cursor()
    c.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# 时间API
@app.route('/api/time')
def get_time():
    now = datetime.now()
    return jsonify({
        'success': True,
        'data': {
            'time': now.strftime('%H:%M:%S'),
            'date': now.strftime('%Y-%m-%d'),
            'day_of_week': now.strftime('%A'),
            'timestamp': int(now.timestamp())
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)