// Tạo một thư mục Data/ và đặt file này vào đó
using Microsoft.EntityFrameworkCore;

public class ApplicationDbContext : DbContext
{
    public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options) : base(options)
    {
    }

    // Tên của bảng trong database sẽ là "Products"
    public DbSet<Product> Products { get; set; }
}