from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from config import Config
from models import db
from routes.auth_routes import bp as auth_bp
from routes.artisan_routes import bp as artisan_bp
from routes.product_routes import bp as product_bp
from routes.analytics_routes import bp as analytics_bp


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)
    CORS(app)  # Enable CORS for all routes
    db.init_app(app)
    migrate = Migrate(app, db)
    jwt = JWTManager(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(artisan_bp)
    app.register_blueprint(product_bp)
    app.register_blueprint(analytics_bp)

    @app.route('/health')
    def health():
        return jsonify({'status': 'ok'})

    return app


if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()  # Create tables if they don't exist
    app.run(host='0.0.0.0', port=5000, debug=True)
