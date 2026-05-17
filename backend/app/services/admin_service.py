from app.repositories import admin_repository


def get_admin_stats(db):
    return {
        "total_users": admin_repository.get_total_users(db),
        "total_tasks": admin_repository.get_total_tasks(db),
        "completed_tasks": admin_repository.get_completed_tasks(db),
        "pending_tasks": admin_repository.get_pending_tasks(db),
        "deleted_tasks": admin_repository.get_deleted_tasks(db),
    }


def get_user_task_stats(db):
    users = admin_repository.get_all_users(db)

    results = []

    for user in users:
        results.append({
            "username": user.username,
            "email": user.email,
            "total_tasks": admin_repository.get_user_task_count(db, user.id),
            "completed_tasks": admin_repository.get_user_completed_task_count(db, user.id),
            "pending_tasks": admin_repository.get_user_pending_task_count(db, user.id)
        })

    return results