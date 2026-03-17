from ..models.user import User


def get_all_users():
    return User.query.all()


def get_user_by_id(user_id):
    return User.query.get_or_404(user_id)
