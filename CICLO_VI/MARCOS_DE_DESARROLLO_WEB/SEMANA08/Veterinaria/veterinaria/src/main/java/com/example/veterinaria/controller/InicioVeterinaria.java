package com.example.veterinaria.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class InicioVeterinaria {

    // Carga la página principal
    @GetMapping({"/", "/Inicio", "/inicio"})
    public String inicio() {
        return "index";
    }

    // Acepta la ruta con y sin .html
    @GetMapping({"/confirmacion", "/confirmacion.html"})
    public String confirmacion() {
        return "confirmacion";
    }
}
