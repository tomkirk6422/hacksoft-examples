class AuditViewSetMixin:
    """
    This mixin saves the user id when an object is updated or created
    This mixin can only be used in conjuction with mixins.CreateModelMixin and mixins.UpdateModelMixin
    """

    def perform_create(self, serializer):
        user = getattr(self.request, "user", None)
        user_id = getattr(user, "id", None)

        if user and user_id:
            serializer.save(created_by_id=user_id, updated_by_id=user_id)
        else:
            serializer.save()

    def perform_update(self, serializer):
        user = getattr(self.request, "user", None)
        user_id = getattr(user, "id", None)
        if user and user_id:
            serializer.save(updated_by_id=user_id)
        else:
            serializer.save()
