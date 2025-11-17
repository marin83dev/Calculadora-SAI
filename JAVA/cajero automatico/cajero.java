import java.util.ArrayList;
import java.util.Scanner;

public class cajero {
    public static void main(String[]args){
        Scanner Scanner = new Scanner(System.in);
        double saldo = 1000.0; //Saldo inicial
        ArrayList<String> historial = new ArrayList<>();
        int opcion;

            System.out.println("\n--- CAJERO AUTOMÁTICO ---");
            System.out.println("1. Ver saldo");
            System.out.println("2. Ingresar dinero");
            System.out.println("3. Sacar dinero");
            System.out.println("4. Ver historial");
            System.out.println("5. Salir");
            System.out.print("Elige una opción: ");
            int quitar = Scanner.nextInt();
            opcion = Scanner.nextInt();
            
            switch (opcion) {
                case 1:
                    System.out.println(saldo);
                    break;
                case 2:
                    System.out.println("Cuanto quieres ingresar? ");
                    double ingreso = Scanner.nextDouble();
                    if (ingreso>0){
                        saldo += ingreso;
                        historial.add("Ingreso: +" + ingreso + "$");
                        System.err.println("Ingrso realizado");
                    }else{
                        System.err.println("Operacion no valida");
                    }
                    break;
                case 3:
                    if (saldo>=0){
                        saldo -= quitar; 
                    }
                default:
                    break;
        };
    };
};