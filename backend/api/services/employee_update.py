from django.db import transaction
from api.models import Skill, Employee, Department
from typing import Optional, List
from django.core.exceptions import ValidationError


@transaction.atomic
def employee_update(
    *,
    employee_id: int,
    request_user,
    department_id: Optional[int] = None,
    skill_ids: Optional[List[int]] = None,
    is_active: Optional[bool] = None,
):
    department = None
    errors = {}
    employee = None

    try:
        employee = Employee.objects.get(id=employee_id)
    except Employee.DoesNotExist:
        errors["employee"] = "Employee does not exist"

    if department_id:
        try:
            department = Department.objects.get(id=department_id)
        except Department.DoesNotExist:
            errors["department"] = "Department does not exist"

        if department and not department.is_active:
            errors["department"] = "Department must be active"

    skills = []
    if skill_ids:
        for skill_id in skill_ids:
            try:
                skill = Skill.objects.get(id=skill_id)
            except skill.DoesNotExist:
                errors["skill_ids"] = "One or more skills do not exist"
            if not skill.is_active:
                errors["skill_ids"] = "One or more skills is not active"
            skills.append(skill)

    if len(skills) < 1:
        errors["skill_ids"] = "Employee must have at least 1 skill"

    if employee and employee.user is not request_user:
        errors["employee"] = "Employee user must match request user"

    if errors:
        raise ValidationError(errors)

    if department:
        employee.department = department

    if skills:
        employee.skills.set(skills)

    if is_active is not None:
        employee.is_active = is_active

    employee.full_clean()
    employee.save()

    return employee
