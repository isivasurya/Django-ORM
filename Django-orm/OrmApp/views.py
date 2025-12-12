import csv
from django.http import JsonResponse
from django.shortcuts import render
from django.db.models import Q

from OrmApp.models import *


from django.db.models import *

# Create your views here.
def home(request):
    # Select
    Emps= Employee.objects.all()
    Depts =Department.objects.all()
    
    # Insert
    # InsertIntoDept = Department(name="Admin")
    # InsertIntoDept.save()

    # ---------------------------------------------------------------------------------

    # update
    # upd = Employee.objects.filter(name="Sai").update(salary=50000)
    # upd2 = Employee.objects.filter(name="Arjun").update(department=7,salary="16000")

    # ----------------------------------------------------------------------------------

    # Single delete
    # delete = Employee.objects.filter(id=94).delete()
    # Range Delete
    # delete = Department.objects.filter(id__range=[8,19]).delete()

    # -----------------------------------------------------------------------------------
    
    # Single Insert Again
    # AddNewEmp=Employee(name="Raja",email="rajamani@example.com",salary=20000,department_id=7)
    # AddNewEmp.save()
  
    # Single filter
    filter1= Employee.objects.filter(name="Arjun")

    # Double Filter with Q - And
    QfilterAnd = Employee.objects.filter(Q(name="Arjun") & Q(department=7))
    
    # Double Filter with Q - Or
    QfilterOr = Employee.objects.filter(Q(department=1) | Q(name="Vihaan"))

    # --------------------------------------------------------------------------------------

    # Specific Columns as list -  Limitation can only one brings
    Deptlist = list(Department.objects.values_list('name',flat=True))
    print(Deptlist,"List of departments")


    # --------------------------------------------------------------------------------------

    # Look ups - 

    # Greater Than equal - Syntax = dbcol__gte = value
    SalGreatThanEqual70k = Employee.objects.filter(salary__gte=70000)
    # print(SalGreatThanEqual70k)

    # Greater than -  Syntax = dbcol__gt = value
    SalGreatThan75k = Employee.objects.filter(salary__gt=70000)
    # print(SalGreatThan75k)

    # Lesser Than Equal -  Syntax = dbcol__lte = value
    SalLesserThanEqual20k = Employee.objects.filter(salary__lte=20000)

    # Lesser Than  -  Syntax = dbcol__lt = value
    SalLesserThan20k = Employee.objects.filter(salary__lt=20000)

    #Rangle - Syntax = dbcol__range = value
    SalInRange65to70k = Employee.objects.filter(salary__range=[65000,70000])

    # IN - Syntax = dbcol__in = value
    Sal_IN_60_70k = Employee.objects.filter(salary__in=[65000,70000])
    
    # startswith - Syntax = dbcol__startswith = value
    Name_Starts_with = Employee.objects.filter(name__startswith="S")

    # ends with - Syntax = dbcol__endswith = value
    Name_Ends_with = Employee.objects.filter(name__endswith="h")
    print(Name_Ends_with)

    # contains - Syntax = dbcol__contains = value
    Name_contains = Employee.objects.filter(name__contains="ru")

    # icontains -  Syntax = dbcol__icontains = value
    Name_icontains = Employee.objects.filter(name__icontains="DD")

    # -----------------------------------------------------------------------------------

    # ORDERING

    # Ascending order - Syntax = .order_by("dbfield name")
    Name_Asc = list(Department.objects.all().order_by("name"))
    print(Name_Asc) 

    # Descending order - Syntax = .order_by("-dbfield name") - pre fixed by "-"
    Name_Dsc = list(Department.objects.all().order_by("-name"))
    print(Name_Dsc) 

    # Descending order - Syntax = .order_by("-dbfield name") - pre fixed by "-"
    Asc_Dsc_Emp_Name_Sal = list(Employee.objects.all().order_by("name","-salary"))
     
    # ---------------------------------------------------------------------------------------

    # LIMITING
    LimitingBySlicing =Department.objects.all()[:3]

    LimitingBySlicingReverse =Department.objects.all()[3:]

    LimitingByFirst = Department.objects.all().first()
    # print(LimitingByFirst)
    LimitingByLast = Department.objects.all().last()
    # print(LimitingByLast)

    # -----------------------------------------------------------------------------------------

    # Count 
    CountofDept =Department.objects.all().count()

    # Count with filter
    CountOf65kAboveSal = Employee.objects.filter(salary__gte=65000).count()

    # ------------------------------------------------------------------------------------------

    # Aggregate - Count , Min , Max , Sum ,Avg

    CountEmpid=Employee.objects.aggregate(totalemp=Count('name'))

    TotalSal = Employee.objects.aggregate(TotalSal=Sum('salary'))

    AverageCount = Employee.objects.aggregate(AvgSalary=Avg('salary'))

    MaxSalary =Employee.objects.aggregate(MaxSal=Max('salary'))

    MinSalary =Employee.objects.aggregate(MinSal=Min('salary'))

    MultipleAggregate =Employee.objects.aggregate(SalAvg=Avg('salary'),SalMax=Max('salary'),SalMin=Min('salary'))
    

    # -----------------------------------------------------------------------------------------------

    # Annotation 
    # Total count of employees by each department 
    DeptEmpCount = Employee.objects.values('department').annotate(EmpByDept=Count('name'))
    print(DeptEmpCount)

    # Sum of salary by each department
    SalaryByEachDept = Employee.objects.values('department').annotate(SalaryByEachDept=Sum('salary'))
    print(SalaryByEachDept)
    
    # Avg of salary by each deptartment
     # Sum of salary by each department
    SalaryAvgByEachDept = Employee.objects.values('department').annotate(SalaryAvgByEachDept=Avg('salary'))
    print(SalaryAvgByEachDept)

    # annotate with filter
    SalaryTotalByEachDept_gte50k = (
                                    Employee.objects
                                    .values('department')
                                    .annotate(total=Avg('salary'))
                                    .filter(total__gte=50000)
                                )
    print(SalaryTotalByEachDept_gte50k)

    # -----------------------------------------------------------------------------------------------------------

    # CASE , WHEN AND VALUE
    
    CaseAndWhen =Employee.objects.annotate(sal_level=Case(
        When(salary__lte=20000, then=Value('Low')),
        When(salary__range=[21000,50000],then=Value('Medium')),
        When(salary__range=[50000,70000],then=Value('High')), 
        When(salary__gte=70000,then=Value('Very High'))
    ))

    print(CaseAndWhen,"case and when")

    # -------------------------------------------------------------------------------------------------------------

    # Join Inner Joins using Search_related
    employees = Employee.objects.select_related('department').all()
    for emp in employees:
        print(emp.name, emp.department.name) 

    # Pre fetch related

    departments = Department.objects.prefetch_related('employee_set').all()

    for dept in departments:
        print(dept.name)
        for emp in dept.employee_set.all():
            print("   ", emp.name)


    context={
        'Emps':Emps,
        'Depts': Depts,
        'filter1':filter1,
        'QfilterAnd':QfilterAnd,
        'QfilterOr': QfilterOr,
        'Deptlist':Deptlist,
        'SalGreatThanEqual70k':SalGreatThanEqual70k,
        'SalGreatThan75k':SalGreatThan75k,
        'SalLesserThanEqual20k':SalLesserThanEqual20k,
        'SalLesserThan20k':SalLesserThan20k,
        'SalInRange65to70k':SalInRange65to70k,
        'Sal_IN_60_70k':Sal_IN_60_70k,
        'Name_Starts_with':Name_Starts_with,
        'Name_Ends_with':Name_Ends_with,
        'Name_contains':Name_contains,
        'Name_icontains':Name_icontains,
        'Name_Asc':Name_Asc,
        'Name_Dsc':Name_Dsc,
        'Asc_Dsc_Emp_Name_Sal':Asc_Dsc_Emp_Name_Sal,
        'LimitingBySlicing':LimitingBySlicing,
        'LimitingBySlicingReverse':LimitingBySlicingReverse,
        'LimitingByFirst':LimitingByFirst,
        'LimitingByLast':LimitingByLast,
        'CountofDept':CountofDept,
        'CountOf65kAboveSal':CountOf65kAboveSal,
        'CountEmpid':CountEmpid,
        'AverageCount':AverageCount,
        'MaxSalary':MaxSalary,
        'MinSalary':MinSalary,
        'MultipleAggregate':MultipleAggregate,
        'DeptEmpCount':DeptEmpCount,
        'TotalSal':TotalSal,
        'SalaryByEachDept':SalaryByEachDept,
        'SalaryAvgByEachDept':SalaryAvgByEachDept,
        'CaseAndWhen':CaseAndWhen
       }

    return render(request,"home.html",context)


def upload_csv(request):
    if request.method == 'POST':
        file = request.FILES['file']

        if not file.name.endswith('.csv'):
            return JsonResponse({'message': 'Please upload a CSV file'}, status=400)

        decoded_file = file.read().decode('utf-8').splitlines()
        reader = csv.reader(decoded_file)
        next(reader)  # skip header

        employees = []
        for row in reader:
            name, email, salary, dept_name = row
            dept, _ = Department.objects.get_or_create(name=dept_name.strip())
            employees.append(
                Employee(name=name.strip(), email=email.strip(), salary=salary, department=dept)
            )

        Employee.objects.bulk_create(employees, ignore_conflicts=True)

        return JsonResponse({'message': f'{len(employees)} employees uploaded successfully!'})

    return JsonResponse({'message': 'Invalid request'}, status=405)