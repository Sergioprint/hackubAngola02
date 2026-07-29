from .models import Like


def InteractionService(user, post):

    like, created = Like.objects.get_or_create(
        user=user,
        post=post
    )

    if created:
        return True

    like.delete()
    return False