package com.example.product;
import jakarta.persistence.*;
@Entity @Table(name = "products")
public class Product {
  @Id @GeneratedValue(strategy = GenerationType.IDENTITY) public Integer id;
  public String name;
  public java.math.BigDecimal price;
}
