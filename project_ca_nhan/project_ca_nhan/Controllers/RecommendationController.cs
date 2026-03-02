using Microsoft.AspNetCore.Mvc;

namespace project_ca_nhan.Models
{
    public class RecommendationController : Controller
    {
        private readonly RecommendationService _recommendationService;

        public RecommendationController(RecommendationService recommendationService)
        {
            _recommendationService = recommendationService;
        }

        // Trang form ban đầu
        [HttpGet]
        public IActionResult Index()
        {
            return View();
        }

        // Xử lý form gửi tên sản phẩm
        [HttpPost]
        public async Task<IActionResult> Index(string productName)
        {
            try
            {
                var result = await _recommendationService.GetRecommendationsByNameAsync(productName);
                return View(result); // truyền kết quả về lại view
            }
            catch (Exception ex)
            {
                ViewBag.Error = ex.Message;
                return View();
            }
        }
    }
}
public class RecommendationDto
{
    public int Id { get; set; }
    public string Name { get; set; }
    public double Price { get; set; }
    public string Photo { get; set; }
}
