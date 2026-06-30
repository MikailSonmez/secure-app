from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer
from .algorithms import (
    bubble_sort, quick_sort,
    binary_search, linear_search,
    stack_demo, queue_demo,
    fibonacci, factorial
)


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticated]


@api_view(["POST"])
def run_algorithm(request):
    algo = request.data.get("algorithm")
    params = request.data.get("params", {})

    try:
        if algo == "bubble_sort":
            result = bubble_sort(params.get("arr", []))
        elif algo == "quick_sort":
            result = quick_sort(params.get("arr", []))
        elif algo == "binary_search":
            result = binary_search(params.get("arr", []), params.get("target", 0))
        elif algo == "linear_search":
            result = linear_search(params.get("arr", []), params.get("target", 0))
        elif algo == "stack":
            result = stack_demo(params.get("ops", []))
        elif algo == "queue":
            result = queue_demo(params.get("ops", []))
        elif algo == "fibonacci":
            result = fibonacci(params.get("n", 5))
        elif algo == "factorial":
            result = factorial(params.get("n", 5))
        else:
            return Response({"error": "Unknown algorithm"}, status=400)

        return Response({"algorithm": algo, "result": result})

    except Exception as e:
        return Response({"error": str(e)}, status=500)