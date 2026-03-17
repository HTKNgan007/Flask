import os
from app import create_app

app = create_app(os.getenv('FLASK_ENV', 'development'))

@app.route('/')
def index():
    return {'message': 'API is running!'}   

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=app.config['DEBUG'])

