class SiteProfile:
    def __init__(self, name, url, tags, description):
        self.name = name
        self.url = url
        self.tags = tags
        self.description = description

    def summary(self):
        tag_str = ", ".join(self.tags)
        return (
            f"站点名称：{self.name}\n"
            f"站点地址：{self.url}\n"
            f"核心标签：{tag_str}\n"
            f"简介：{self.description}\n"
        )


class SiteSummaryGenerator:
    def __init__(self, profiles=None):
        self.profiles = profiles if profiles else []

    def add_profile(self, profile):
        self.profiles.append(profile)

    def generate_all(self):
        output_lines = []
        output_lines.append("=" * 48)
        output_lines.append("站点资料结构化摘要")
        output_lines.append("=" * 48)
        for idx, p in enumerate(self.profiles, 1):
            output_lines.append(f"\n--- 站点 {idx} ---")
            output_lines.append(p.summary())
        output_lines.append("=" * 48)
        return "\n".join(output_lines)

    def write_to_file(self, filepath):
        content = self.generate_all()
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"摘要已写入：{filepath}")


def build_default_profiles():
    return [
        SiteProfile(
            name="中国竞彩网",
            url="https://cn-cns-jingcai.com",
            tags=["竞彩", "体育", "彩票信息"],
            description="提供中国体育竞彩赛事数据、开奖结果及相关资讯。"
        ),
        SiteProfile(
            name="示例站点A",
            url="https://example-a.test",
            tags=["示例", "数据"],
            description="这是一个用于演示的站点，包含结构化示例数据。"
        ),
        SiteProfile(
            name="示例站点B",
            url="https://example-b.test",
            tags=["工具", "参考"],
            description="另一个示例站点，展示标签与描述的组织方式。"
        ),
    ]


def run_demo():
    profiles = build_default_profiles()
    generator = SiteSummaryGenerator(profiles)
    print(generator.generate_all())


def save_summary(output_path="site_summary_output.txt"):
    profiles = build_default_profiles()
    generator = SiteSummaryGenerator(profiles)
    generator.write_to_file(output_path)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--save":
        save_summary()
    else:
        run_demo()