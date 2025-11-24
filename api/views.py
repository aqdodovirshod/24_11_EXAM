from datetime import datetime
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer


class TaskListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)
        title = self.request.query_params.get("title")
        if title:
            queryset = queryset.filter(title__icontains=title)

        date_obj = self.request.query_params.get("d", None)
        if date_obj:
            try:
                filter_date = datetime.strptime(date_obj, "%Y-%m-%d")
                queryset = queryset.filter(
                    created_at__year=filter_date.year,
                    created_at__month=filter_date.month,
                    created_at__day=filter_date.day
                )
            except ValueError:
                pass
        return queryset



class TaskRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
