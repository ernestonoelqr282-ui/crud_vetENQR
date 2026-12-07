from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape

from .models import Cliente
from .forms import ClienteForm, RegistroForm, BusquedaClienteForm  # <-- OJO: Agregamos BusquedaClienteForm
import datetime
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def create_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cliente_list')
    else:
        form = ClienteForm()
    return render(request, 'clientes/cliente_form.html', {'form': form})


def cliente_list(request):
    busqueda = request.GET.get('busqueda', '')
    if busqueda:
        clientes = Cliente.objects.filter(
            nombre__icontains=busqueda
        ) | Cliente.objects.filter(
            apellidos__icontains=busqueda
        )
    else:
        clientes = Cliente.objects.all()

    form_busqueda = BusquedaClienteForm(initial={'busqueda': busqueda})

    return render(request, 'clientes/cliente_list.html', {
        'clientes': clientes,
        'form_busqueda': form_busqueda,
        'busqueda_actual': busqueda,
    })


@login_required
def delete_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        cliente.delete()
        return redirect('cliente_list')
        
    return render(request, 'clientes/cliente_confirm_delete.html', {'cliente': cliente})


@login_required
def update_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('cliente_list')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'clientes/cliente_form.html', {'form': form})


def generar_pdf_cliente(request):
    busqueda = request.GET.get('busqueda', '')
    
    if busqueda:
        clientes = Cliente.objects.filter(
            nombre__icontains=busqueda
        ) | Cliente.objects.filter(
            apellidos__icontains=busqueda
        )
    else:
        clientes = Cliente.objects.all()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="clientes.pdf"'

    pdf = canvas.Canvas(response, pagesize=letter)  # CORREGIDO: pagesize
    pdf.setTitle("reporte de clientes")

    width, height = letter
    pdf.setFont("Helvetica-Bold", 16)
    texto = "lista de clientes"
    if busqueda:
        texto += f" (filtro: '{busqueda}')"
    pdf.drawString(100, height - 40, texto)

    # Encabezados de la tabla
    encabezados = ["nombre", "apellido", "fecha de nac."]
    x_inicial = 100
    y = height - 80
    pdf.setFont("Helvetica-Bold", 12)
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial + i * 150, y, encabezado)

    y -= 10
    pdf.line(100, y, width - 100, y)

    y -= 20
    pdf.setFont("Helvetica", 12)
    for cliente in clientes:
        pdf.drawString(100, y, cliente.nombre or "")
        pdf.drawString(250, y, cliente.apellidos or "")
        fecha_texto = cliente.fecha_nac.strftime("%d-%m-%Y") if cliente.fecha_nac else ""
        pdf.drawString(400, y, fecha_texto)
        
        y -= 20
        if y < 50:
            pdf.showPage()
            y = height - 50
            
    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30, 20, f"fecha de generacion: {fecha_generacion}")
    pdf.showPage()
    pdf.save()
    return response


def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():  # CORREGIDO: Faltaban los paréntesis ()
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})


def index(request):
    return render(request, 'clientes/indexENQR.html')