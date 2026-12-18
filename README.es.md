# ARA 1542 — Guía de Derechos de la Niñez y la Adolescencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Cada derecho en el hilo de la cometa, ninguno en el suelo.

**explicador de derechos de la niñez y la adolescencia para familias** · Python · local-first · `127.0.0.1:15420`

![print](assets/print.png)

## Qué hace

Puntúa un cuaderno local de elementos de derechos/incidentes (estado, peso, días de espera, evidencia, gravedad), muestra prioridades en orden, calcula cobertura de evidencia y promedios por categoría y emite notas honestas de próximos pasos. Todo funciona sin conexión en su máquina; sin cuenta, sin nube, sin telemetría.

## Demo determinista

```bash
./bin/ara1542 demo
./bin/ara1542 guide exemplo/notebook.json
```

The fixed fictional demo (reference date 2026-12-18) scores **58/100** and lists its priorities and notes. Example input: [`exemplo/notebook.json`](exemplo/notebook.json).

![chart](assets/grafico.svg)

## Cómo ejecutar

```bash
make serve        # or: ./bin/ara1542 serve
make demo
make grafico
make check
```

Abra la URL local impresa. La interfaz es completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada.

## API

JSON de entrada/salida. El cuerpo del POST es el objeto-cuaderno mostrado en el archivo de ejemplo.

- `GET /api/health` → `{"ok":true,"agente":"ara1542","porta":15420}`
- `GET /api/demo` → demo input + result
- `POST /api/guide` → scored result (also `POST /api/analyze`)

## Pruebas

```bash
make test
make check
```

Las pruebas cubren puntuación, validación, notas especiales, diccionarios trilingües (mismas claves EN/PT/ES), enlaces de README, endpoints health/demo y gráfico determinista.

## Privacidad

Escucha solo en 127.0.0.1. Su cuaderno nunca sale de la máquina. Guarde registros sensibles cifrados y con respaldo fuera de esta herramienta.

## Límites honestos

⚠️ Organizador educativo solamente — no es asesoría jurídica ni sustituye a un abogado, defensoría, escuela, sindicato u organismo oficial.

Reglas, plazos y canales varían por ciudad, escuela, empleador y país, y cambian. Esta herramienta organiza información; no decide derechos, no diagnostica daño ni sustituye ayuda profesional/oficial. En peligro, contacte primero los servicios locales de emergencia.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
