using Microsoft.AspNetCore.Mvc;
using project_ca_nhan.Services;

namespace project_ca_nhan.Controllers
{
    public class ChatController : Controller
    {
        private readonly ChatAIService _chatService;

        public ChatController(ChatAIService chatService)
        {
            _chatService = chatService;
        }

        [HttpGet]
        public IActionResult Index()
        {
            return View();
        }

        [HttpPost]
        public async Task<IActionResult> Ask(string message)
        {
            var aiResponse = await _chatService.SendMessageAsync(message);
            return Json(new { response = aiResponse });
        }
    }
}
