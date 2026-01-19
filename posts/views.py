from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.exceptions import PermissionDenied
from posts.models import PostModel, CommentModel
from posts.serializers import PostListApiViewSerializer, CommentListApiViewSerializer, PostDetailApiViewSerializer, CommentDetailApiViewSerializer
from rest_framework.pagination import PageNumberPagination


class PostListApiView(generics.ListCreateAPIView):
    queryset = PostModel.objects.filter(is_published=True)
    serializer_class = PostListApiViewSerializer
    pagination_class = PageNumberPagination
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailApiView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostDetailApiViewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self): # type: ignore
        if self.request.method == 'GET':
            return PostModel.objects.filter(is_published=True)
        else:
            return PostModel.objects.all()

    def perform_update(self, serializer):
        if serializer.instance.author != self.request.user:
            raise PermissionDenied('только автор может редактировать')
        serializer.save()

    def perform_destroy(self, instance):
        if instance.author != self.request.user:
            raise PermissionDenied('только автор может удалять')
        instance.delete()


class CommentListApiView(generics.ListCreateAPIView):
    serializer_class = CommentListApiViewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self): # type: ignore
        post_id = self.kwargs['post_id']
        return CommentModel.objects.filter(post_id=post_id, is_approved=True)

    def perform_create(self, serializer):
        post_id = self.kwargs['post_id']
        serializer.save(author=self.request.user, post_id=post_id)


class CommentDetailApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CommentModel.objects.all()
    serializer_class = CommentDetailApiViewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_update(self, serializer):
        if serializer.instance.author != self.request.user:
            raise PermissionDenied('только автор может редактировать')
        serializer.save()

    def perform_destroy(self, instance):
        if instance.author != self.request.user:
            raise PermissionDenied('только автор может удалять')
        instance.delete()