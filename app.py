from flask import Flask, request, jsonify
from models import advertisements, get_next_id, Advertisement

app = Flask(__name__)


# POST - Создание объявления
@app.route('/api/ads', methods=['POST'])
def create_advertisement():
    try:
        data = request.get_json()

        # Проверка обязательных полей
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400

        required_fields = ['title', 'description', 'owner']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Field "{field}" is required'}), 400

        # Создание нового объявления
        ad_id = get_next_id()
        new_ad = Advertisement(
            id=ad_id,
            title=data['title'],
            description=data['description'],
            owner=data['owner']
        )

        advertisements[ad_id] = new_ad

        return jsonify({
            'id': new_ad.id,
            'title': new_ad.title,
            'description': new_ad.description,
            'creation_date': new_ad.creation_date.isoformat(),
            'owner': new_ad.owner,
            'message': 'Advertisement created successfully'
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# GET - Получение всех объявлений
@app.route('/api/ads', methods=['GET'])
def get_all_advertisements():
    try:
        ads_list = []
        for ad in advertisements.values():
            ads_list.append({
                'id': ad.id,
                'title': ad.title,
                'description': ad.description,
                'creation_date': ad.creation_date.isoformat(),
                'owner': ad.owner
            })

        return jsonify({
            'count': len(ads_list),
            'advertisements': ads_list
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# GET - Получение объявления по ID
@app.route('/api/ads/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    try:
        ad = advertisements.get(ad_id)

        if not ad:
            return jsonify({'error': 'Advertisement not found'}), 404

        return jsonify({
            'id': ad.id,
            'title': ad.title,
            'description': ad.description,
            'creation_date': ad.creation_date.isoformat(),
            'owner': ad.owner
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# PUT - Редактирование объявления
@app.route('/api/ads/<int:ad_id>', methods=['PUT'])
def update_advertisement(ad_id):
    try:
        ad = advertisements.get(ad_id)

        if not ad:
            return jsonify({'error': 'Advertisement not found'}), 404

        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400

        # Обновление полей
        if 'title' in data:
            ad.title = data['title']
        if 'description' in data:
            ad.description = data['description']
        if 'owner' in data:
            ad.owner = data['owner']

        return jsonify({
            'id': ad.id,
            'title': ad.title,
            'description': ad.description,
            'creation_date': ad.creation_date.isoformat(),
            'owner': ad.owner,
            'message': 'Advertisement updated successfully'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# DELETE - Удаление объявления
@app.route('/api/ads/<int:ad_id>', methods=['DELETE'])
def delete_advertisement(ad_id):
    try:
        ad = advertisements.get(ad_id)

        if not ad:
            return jsonify({'error': 'Advertisement not found'}), 404

        del advertisements[ad_id]
        return jsonify({'message': 'Advertisement deleted successfully'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# Корневой маршрут
@app.route('/')
def home():
    return jsonify({
        'message': 'Advertisement REST API',
        'endpoints': {
            'GET /api/ads': 'Get all advertisements',
            'GET /api/ads/<id>': 'Get advertisement by ID',
            'POST /api/ads': 'Create new advertisement',
            'PUT /api/ads/<id>': 'Update advertisement',
            'DELETE /api/ads/<id>': 'Delete advertisement'
        }
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)