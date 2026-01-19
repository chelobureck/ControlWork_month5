from rest_framework import serializers
from posts.models import CommentModel, PostModel

class CommentListApiViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentModel
        fields = 'id post author_view body created_at'.split()


class PostListApiViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostModel
        fields = 'id title author_view created_at'.split()


class CommentDetailApiViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentModel
        fields = '__all__'
        read_only_fields = ['author', 'created_at', 'is_approved']


class PostDetailApiViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostModel
        fields = '__all__'
        read_only_fields = ['author', 'created_at', 'updated_at']