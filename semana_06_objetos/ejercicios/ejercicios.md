# Batería de ejercicios · Semana 06 · Programación orientada a objetos

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** antes de escribir una clase, escribe en un comentario qué datos tiene y qué acciones puede hacer. Si una «clase» no tiene datos o no tiene acciones, probablemente basta con un diccionario o una función.

## Bloque A · Clases básicas

- [ ] **01** · `ej01_persona.py` · *Básico* · Crea `Persona(nombre, edad)` con `__str__` y un método `cumplir_anios()`.
- [ ] **02** · `ej02_rectangulo.py` · *Básico* · Crea `Rectangulo(ancho, alto)` con métodos `area()` y `perimetro()`, y una propiedad `es_cuadrado`.
- [ ] **03** · `ej03_contador.py` · *Básico* · Crea `Contador` con métodos `incrementar`, `decrementar` y `reiniciar`. No debe bajar de cero.
- [ ] **04** · `ej04_cuenta.py` · *Medio* · Crea `CuentaBancaria` con saldo privado, `ingresar`, `retirar` (con excepción `SaldoInsuficiente`) y una propiedad `saldo` de solo lectura.
- [ ] **05** · `ej05_punto.py` · *Medio* · Crea `Punto(x, y)` con `distancia_a(otro)`, `__eq__` y `__repr__`.
- [ ] **06** · `ej06_fraccion.py` · *Reto* · Crea `Fraccion(num, den)` con `__str__`, simplificación automática y operaciones `+` y `*` mediante `__add__` y `__mul__`.
- [ ] **07** · `ej07_vector2d.py` · *Medio* · Crea `Vector2D` con `+`, `-`, multiplicación por escalar, `__abs__` (módulo) y `__repr__`.
- [ ] **08** · `ej08_contador_instancias.py` · *Medio* · Añade a una clase un atributo de clase que cuente cuántas instancias se han creado.
- [ ] **09** · `ej09_desde_cadena.py` · *Medio* · Añade a `Persona` un `@classmethod desde_cadena("Ana,30")` y un `@staticmethod es_mayor_de_edad(edad)`.
- [ ] **10** · `ej10_propiedad_validada.py` · *Medio* · Crea `Termometro` con una propiedad `celsius` cuyo *setter* rechace temperaturas por debajo de -273,15 y una propiedad calculada `fahrenheit`.

## Bloque B · Herencia, polimorfismo y métodos especiales

- [ ] **11** · `ej11_animales.py` · *Básico* · Crea `Animal` con `hablar()`, y `Perro` y `Gato` que lo sobrescriban. Recorre una lista mixta.
- [ ] **12** · `ej12_empleados.py` · *Medio* · Crea `Empleado` y `Gerente(Empleado)` con salario; el gerente añade un bonus. Usa `super().__init__`.
- [ ] **13** · `ej13_figuras_abstractas.py` · *Medio* · Crea la clase abstracta `Figura` (módulo `abc`) con `area()` abstracto e impleméntala en `Circulo` y `Cuadrado`. Intenta instanciar `Figura` y observa el error.
- [ ] **14** · `ej14_ordenar_objetos.py` · *Medio* · Implementa `__lt__` en una clase y ordena con `sorted` una lista de objetos. Prueba también `sorted(..., key=...)`.
- [ ] **15** · `ej15_playlist.py` · *Medio* · Crea `Playlist` con `__len__`, `__getitem__` e `__iter__` para poder usar `len()`, `[]` y `for`.
- [ ] **16** · `ej16_composicion.py` · *Medio* · Crea `Coche` que **tenga** un `Motor` (composición) y delegue en él `arrancar()`. Explica en un comentario por qué no usas herencia.
- [ ] **17** · `ej17_pila_cola.py` · *Medio* · Implementa `Pila` y `Cola` con una lista o `deque` y métodos `apilar/desapilar` y `encolar/desencolar`.
- [ ] **18** · `ej18_str_repr.py` · *Básico* · Escribe una clase con `__str__` y `__repr__` distintos. Comprueba qué usa `print` y qué usa la consola interactiva.
- [ ] **19** · `ej19_mixin.py` · *Reto* · Crea un *mixin* `SerializableMixin` con `a_diccionario()` y úsalo en dos clases distintas mediante herencia múltiple.
- [ ] **20** · `ej20_excepciones_propias.py` · *Medio* · Crea una jerarquía de excepciones propias para una clase `Banco` y captura la base para tratar todas.

## Bloque C · Diseño, dataclass y retos

- [ ] **21** · `ej21_producto_dataclass.py` · *Básico* · Crea una `@dataclass Producto(nombre, precio, stock=0)` y compara instancias con `==`.
- [ ] **22** · `ej22_dataclass_avanzada.py` · *Medio* · Crea una `@dataclass(frozen=True, order=True)` y comprueba que es inmutable y ordenable. Usa `field(default_factory=list)` para un atributo lista.
- [ ] **23** · `ej23_inventario.py` · *Medio* · Crea `Inventario` que contenga productos: añadir, quitar, buscar por nombre, valor total y productos con poco stock.
- [ ] **24** · `ej24_carrito.py` · *Medio* · Crea `Carrito` con líneas de producto, descuentos por cantidad y total. Separa `Producto`, `LineaCarrito` y `Carrito`.
- [ ] **25** · `ej25_baraja.py` · *Medio* · Crea `Carta` y `Baraja` (40 cartas españolas) con `barajar()` y `repartir(n)`. Controla que no se pueda repartir más cartas de las que hay.
- [ ] **26** · `ej26_banco.py` · *Reto* · Crea `Banco` con varias cuentas, `transferir(origen, destino, importe)` y un historial de movimientos. Debe ser atómica: si falla, no cambia nada.
- [ ] **27** · `ej27_to_dict.py` · *Medio* · Añade `a_diccionario()` y `desde_diccionario()` a una clase tuya y guarda/lee una lista de objetos en JSON.
- [ ] **28** · `ej28_parking.py` · *Reto* · Diseña un parking con `Vehiculo`, `Coche` y `Moto` (distinta tarifa por hora), plazas limitadas y cálculo del importe a la salida.
- [ ] **29** · `ej29_arbol.py` · *Reto* · Implementa un árbol binario de búsqueda con `insertar`, `buscar` y recorrido en orden.
- [ ] **30** · `ej30_lista_enlazada.py` · *Reto* · Implementa una lista enlazada simple con `agregar`, `eliminar`, `__iter__` y `__len__`.

**Total: 30 ejercicios.**
