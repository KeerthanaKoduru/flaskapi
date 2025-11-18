import pytest
from app import app, db, Student

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

def test_add_student(client):
    response = client.post('/students', json={'name': 'Alice', 'marks': 90})
    assert response.status_code == 201
    data = response.get_json()
    assert data['name'] == 'Alice'
    assert data['marks'] == 90

def test_get_students(client):
    client.post('/students', json={'name': 'Bob', 'marks': 80})
    response = client.get('/students')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]['name'] == 'Bob'

def test_get_student_by_id(client):
    client.post('/students', json={'name': 'Charlie', 'marks': 70})
    response = client.get('/students/1')
    assert response.status_code == 200
    data = response.get_json()
    assert data['name'] == 'Charlie'

def test_update_student(client):
    client.post('/students', json={'name': 'David', 'marks': 60})
    response = client.put('/students/1', json={'name': 'David Updated', 'marks': 65})
    assert response.status_code == 200
    data = response.get_json()
    assert data['name'] == 'David Updated'
    assert data['marks'] == 65

def test_delete_student(client):
    client.post('/students', json={'name': 'Eve', 'marks': 50})
    response = client.delete('/students/1')
    assert response.status_code == 200
    data = response.get_json()
    assert 'deleted' in data['message']

def test_max_marks(client):
    client.post('/students', json={'name': 'Fay', 'marks': 95})
    client.post('/students', json={'name': 'Gus', 'marks': 85})
    response = client.get('/students/maxmarks')
    assert response.status_code == 200
    data = response.get_json()
    assert data[0]['marks'] == 95

def test_min_marks(client):
    client.post('/students', json={'name': 'Hank', 'marks': 55})
    client.post('/students', json={'name': 'Ivy', 'marks': 45})
    response = client.get('/students/minmarks')
    assert response.status_code == 200
    data = response.get_json()
    assert data[0]['marks'] == 45

def test_search_name(client):
    client.post('/students', json={'name': 'Jack', 'marks': 75})
    response = client.get('/students/search/name/Jack')
    assert response.status_code == 200
    data = response.get_json()
    assert data[0]['name'] == 'Jack'

def test_search_marks(client):
    client.post('/students', json={'name': 'Kim', 'marks': 88})
    response = client.get('/students/search/marks/88')
    assert response.status_code == 200
    data = response.get_json()
    assert data[0]['marks'] == 88