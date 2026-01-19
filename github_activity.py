import sys
import urllib.request
import json

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
def fetch_activity(username):
    # 配置你的个人访问令牌 (Personal Access Token)
    # 建议生产环境中使用环境变量获取，初学阶段可以直接粘贴
    url = f"https://api.github.com/users/{username}/events"
    
    # 构建请求并添加 Authorization Header
    req = urllib.request.Request(url)
    
    if GITHUB_TOKEN:
        req.add_header("Authorization", f"token {GITHUB_TOKEN}")
    req.add_header("Authorization", f"token {GITHUB_TOKEN}")
    req.add_header("User-Agent", "Python-Urllib") # GitHub API 要求必须提供 User-Agent

    try:
        with urllib.request.urlopen(req) as response:
            if response.getcode() == 200:
                data = json.loads(response.read().decode())
                
                if not data:
                    print(f"没有找到用户 {username} 的公开活动记录。")
                    return

                print(f"用户 {username} 的最近活动：")
                for event in data[:10]:  # 展示最近 10 条
                    event_type = event['type']
                    repo_name = event['repo']['name']
                    
                    # 简单翻译事件类型，让输出更人性化
                    action = ""
                    if event_type == "PushEvent":
                        count = len(event['payload'].get('commits', []))
                        action = f"推送了 {count} 个 commit 到"
                    elif event_type == "IssuesEvent":
                        action = f"{event['payload']['action']} 了一个 issue 在"
                    elif event_type == "WatchEvent":
                        action = "点赞(Star)了"
                    elif event_type == "CreateEvent":
                        action = "创建了"
                    else:
                        action = event_type
                        
                    print(f"- {action} {repo_name}")
            else:
                print(f"请求失败，状态码: {response.getcode()}")
                
    except urllib.error.HTTPError as e:
        if e.code == 403:
            print("错误 403: API 额度已耗尽，请检查 Token 是否正确。")
        elif e.code == 404:
            print(f"错误 404: 找不到用户 {username}。")
        else:
            print(f"HTTP 错误: {e.code}")
    except Exception as e:
        print(f"发生意外错误: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python github_activity.py <username>")
    else:
        fetch_activity(sys.argv[1])