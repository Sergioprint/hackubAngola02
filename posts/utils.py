from django.utils.timesince import timesince

def post_time(post):
    return timesince(post.publicado_em)