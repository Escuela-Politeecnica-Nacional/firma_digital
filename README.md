# Arquitectura Tecnica y Flujo del Proceso de Firma Digital

Este documento detalla los componentes tecnologicos, el funcionamiento paso a paso de los algoritmos y el flujo de validacion criptografica.

## 1. Herramientas y Librerias
- Lenguaje: Python 3
- Librerias: `cryptography` (Modulo `hazmat`). Utilizada por su implementacion de primitivas criptograficas seguras y actualizadas.

## 2. Algoritmo de Firma: RSA-PSS con SHA-256
El proceso de generacion de la firma digital sigue una secuencia matematica rigurosa para garantizar la seguridad.

### Paso 1: Generacion del Digest (Hash)
- Operacion: Se aplica el algoritmo SHA-256 sobre el contenido de mensaje.txt.
- Proceso: El mensaje de entrada (independientemente de su tamanho) se transforma en una cadena unica de 256 bits.
- Resultado: Un "Digest" o resumen de longitud fija que representa la integridad del mensaje.

### Paso 2: Aplicacion del Padding PSS (Probabilistic Signature Scheme)
- Operacion: Acondicionamiento del Digest segun el estandar PKCS#1 v2.1.
- Proceso:
  1. Se genera un valor aleatorio llamado "salt".
  2. Se combina el Digest con el salt y se aplica la Funcion de Generacion de Mascara (MGF1).
  3. Se rellena con bytes especificos para que el bloque resultante tenga exactamente el mismo tamanho que el modulo de la clave RSA (2048 bits).
- Resultado: Un bloque de datos acolchado y aleatorizado que protege contra ataques de diccionario y patrones conocidos.

### Paso 3: Cifrado con Clave Privada (Operacion RSA)
- Operacion: Exponenciacion modular utilizando la Clave Privada.
- Proceso: Se eleva el bloque de datos resultante del Paso 2 a la potencia del exponente privado, modulo el numero N de la clave.
- Resultado: El archivo firma_bob.bin, que es la firma digital final.

## 3. Flujo Logico de Validacion (Ejecucion de firma_digital.py)
La validacion es el proceso inverso y se ejecuta cuando se corre el script. Sigue este flujo logico:

1. **Extraccion de Componentes**: El script lee simultaneamente la Clave Publica (`clave_publica_bob.pem`), el Mensaje (`mensaje.txt`) y la Firma (`firma_bob.bin`).
2. **Descifrado de la Firma**:
   - Se aplica la Clave Publica sobre el archivo firma_bob.bin.
   - Como la clave publica y privada son matematicamente inversas, esta operacion recupera el "Bloque PSS" original que se creo en el Paso 2 de la firma.
3. **Re-calculo del Digest Local**:
   - El script toma el mensaje.txt actual y le aplica SHA-256 nuevamente de forma independiente.
   - Resultado: Un "Digest de Verificacion".
4. **Validacion de Integridad e Identidad**:
   - El mecanismo PSS descompone el bloque recuperado en el paso 2, extrae el Digest contenido y lo compara bit a bit con el "Digest de Verificacion" calculado localmente en el paso anterior.
5. **Resultado Final**:
   - Si coinciden: Se garantiza que el mensaje no ha cambiado (Integridad) y que solo quien posee la clave privada pudo haberlo generado (Autenticidad). El script imprime: "Firma valida: el mensaje es autentico."
   - Si NO coinciden: Ya sea porque el mensaje fue alterado, la firma no corresponde a esa clave o la clave publica es incorrecta. El script imprime: "Firma invalida o el mensaje fue alterado.